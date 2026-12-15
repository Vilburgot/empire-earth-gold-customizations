"""Manual, transactional upgrades. No network access or background update checks."""
from pathlib import Path
import datetime
import json
import shutil
import engine as e

STATE_FORMAT = 2
INI = 'ageofai/ageofai.ini'


def version(value):
    parts = value.split('.')
    if len(parts) != 3 or not all(p.isdecimal() for p in parts):
        raise RuntimeError('Versão de pacote inválida: ' + value)
    return tuple(int(p) for p in parts)


def read_state(root):
    active = root / e.STATE_FOLDER / 'installation.json'
    if not active.exists():
        return None
    state = json.loads(active.read_text(encoding='utf8'))
    if state.get('state_format', 1) not in [1, STATE_FORMAT]:
        raise RuntimeError('Estado criado por um instalador mais recente. Use uma versão compatível.')
    version(state['version'])
    return state


def state_path(root, path):
    result = Path(path).resolve()
    result.relative_to((root / e.STATE_FOLDER).resolve())
    return result


def checked_backup(root, entry):
    if not entry['existed']:
        return None
    backup = state_path(root, entry['backup'])
    data = backup.read_bytes()
    if e.digest(data) != entry['original_sha256']:
        raise RuntimeError('Backup original ausente ou danificado: ' + str(backup))
    return data


def inventory(state, root, allow_ini=False):
    owned, baseline = {}, {}
    for entry in state['entries']:
        key = (entry['game'], entry['relative'])
        if key in owned:
            raise RuntimeError('Registro de recuperação contém arquivos duplicados.')
        game = Path(state['roots'][entry['game']]).resolve()
        target = e.inside(game, entry['relative'])
        if not target.is_file() or (e.digest(target.read_bytes()) != entry['installed_sha256'] and
                                    not (allow_ini and entry['relative'] == INI)):
            raise RuntimeError('Arquivo gerenciado alterado ou ausente: ' + str(target) +
                               '. Preserve sua edição antes de atualizar ou restaurar.')
        owned[key] = entry
        before = checked_backup(root, entry)
        if before is not None:
            baseline[key] = before
    return owned, baseline


def no_pending(root):
    if (root / e.STATE_FOLDER / 'pending.json').exists():
        raise RuntimeError('Existe uma operação interrompida. Use Recuperar operação antes de continuar.')


def desired(manifest, keys):
    result = set()
    for key in keys:
        result.update((key, row['target']) for row in manifest['games'][key]['patches'])
        result.update((key, row['target']) for row in manifest['runtime'])
        result.update((key, 'Data/Sounds/eevox/' + row['file']) for row in manifest['audio'] if key in row.get('games', ['ee', 'aoc']))
        result.add((key, INI))
    return result


def _state_bytes(state):
    return (json.dumps(state, indent=2, ensure_ascii=False) + '\n').encode('utf8')


def _restore(root, record):
    # Validate all rollback copies and target identities before changing anything.
    copies = []
    for row in record['changes']:
        target = e.inside(Path(record['roots'][row['game']]), row['relative'])
        current = e.digest(target.read_bytes()) if target.is_file() else None
        if current not in [row['before_sha256'], row['after_sha256']]:
            raise RuntimeError('Arquivo mudou após a interrupção: ' + str(target))
        data = None
        if row['existed']:
            data = state_path(root, row['backup']).read_bytes()
            if e.digest(data) != row['before_sha256']:
                raise RuntimeError('Cópia de recuperação danificada: ' + row['relative'])
        copies.append((target, data))
    active = root / e.STATE_FOLDER / 'installation.json'
    if active.exists():
        current_state = json.loads(active.read_text(encoding='utf8'))
        if current_state not in [record['before_state'], record['after_state']]:
            raise RuntimeError('O registro de instalação mudou após a interrupção.')
    for target, data in reversed(copies):
        if data is None:
            if target.exists():
                target.unlink()
        else:
            e.atomic(target, data)
    if record['before_state'] is None:
        if active.exists():
            active.unlink()
    else:
        e.atomic(active, _state_bytes(record['before_state']))


def transact(root, games, plan, before_state, make_state, kind):
    no_pending(root)
    e.ensure_closed()
    needed = sum((len(data) if data is not None else 0) + (target.stat().st_size if target.exists() else 0)
                 for _, _, target, data in plan) + 64 * 1024 * 1024
    for volume in {Path(root.anchor)} | {Path(target.anchor) for _, _, target, _ in plan}:
        if shutil.disk_usage(volume).free < needed:
            raise RuntimeError('Espaço insuficiente para os arquivos e os backups.')
    directory = root / e.STATE_FOLDER
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    transaction = directory / 'backups' / stamp
    transaction.mkdir(parents=True)
    changes = []
    for key, relative, target, data in plan:
        before = target.read_bytes() if target.exists() else None
        backup = e.inside(transaction / 'files' / key, relative)
        if before is not None:
            backup.parent.mkdir(parents=True, exist_ok=True)
            backup.write_bytes(before)
        changes.append(dict(game=key, relative=relative, existed=before is not None, backup=str(backup),
                            before_sha256=e.digest(before) if before is not None else None,
                            after_sha256=e.digest(data) if data is not None else None))
    after_state = make_state(changes, transaction)
    record = dict(kind=kind, phase='prepared', roots={k: str(v) for k, v in games.items()},
                  changes=changes, before_state=before_state, after_state=after_state)
    journal = transaction / 'transaction.json'
    e.atomic(journal, _state_bytes(record))
    pending = directory / 'pending.json'
    e.atomic(pending, _state_bytes(dict(transaction=str(journal))))
    active = directory / 'installation.json'
    try:
        for _, _, target, data in plan:
            if data is None:
                if target.exists():
                    target.unlink()
            else:
                e.atomic(target, data)
        if after_state is None:
            if active.exists():
                active.unlink()
        else:
            e.atomic(active, _state_bytes(after_state))
        record['phase'] = 'committed'
        e.atomic(journal, _state_bytes(record))
    except Exception:
        try:
            _restore(root, record)
            pending.unlink()
        except Exception as recovery_error:
            raise RuntimeError('Operação interrompida; backups preservados. Use Recuperar operação. ' + str(recovery_error))
        raise
    pending.unlink()
    print('Transação concluída:', kind, '— backup:', transaction)


def install(args, manifest, root, games, require_existing=False):
    games = {k: Path(v).resolve() for k, v in games.items()}
    no_pending(root)
    previous = read_state(root)
    if require_existing and previous is None:
        raise RuntimeError('Nenhuma instalação gerenciada encontrada para atualizar.')
    keys = e.selected(args, games)
    owned, baseline = {}, {}
    if previous:
        if version(manifest['version']) < version(previous['version']):
            raise RuntimeError('Pacote mais antigo que a instalação. Use Voltar versão para restaurar um backup.')
        managed_keys = previous.get('managed_games', sorted({row['game'] for row in previous['entries']}))
        if not set(managed_keys).issubset(keys):
            raise RuntimeError('Atualize todos os jogos gerenciados juntos para manter a versão consistente.')
        for key in managed_keys:
            if Path(previous['roots'][key]).resolve() != games[key]:
                raise RuntimeError('A pasta gerenciada mudou. Restaure a localização do backup antes de atualizar.')
        owned, baseline = inventory(previous, root, allow_ini=True)
        print('Atualização manual:', previous['version'], '→', manifest['version'])
    else:
        print('Instalação inicial:', manifest['version'])
    plan, skipped = e.build_plan(args, manifest, games, owned, baseline)
    wanted = desired(manifest, keys)
    # Retired files return to the original baseline, or are removed if the mod created them.
    for key, entry in owned.items():
        if key not in wanted:
            plan.append((key[0], key[1], e.inside(games[key[0]], key[1]), baseline.get(key)))
    print('Validação concluída:', len(plan), 'arquivos a alterar;', len(skipped), 'já no estado esperado.')
    if args.dry_run:
        print('Nenhum arquivo do jogo ou do backup foi alterado.')
        return
    if not plan and (previous is None or previous['version'] == manifest['version']):
        print('Instalação já está nesta versão. Nenhum arquivo foi alterado.')
        return
    def make_state(changes, transaction):
        entries = {key: dict(row) for key, row in owned.items() if key in wanted}
        for change in changes:
            key = (change['game'], change['relative'])
            if key not in wanted:
                continue
            if key not in entries:
                entries[key] = dict(game=key[0], relative=key[1], existed=change['existed'],
                                    original_sha256=change['before_sha256'], backup=change['backup'])
            entries[key]['installed_sha256'] = change['after_sha256']
        # Configurations edited before the update are preserved and recorded as installed.
        for key, row in entries.items():
            if row['relative'] == INI and not any(c['game'] == key[0] and c['relative'] == INI for c in changes):
                row['installed_sha256'] = e.digest(e.inside(games[key[0]], INI).read_bytes())
        return dict(state_format=STATE_FORMAT, version=manifest['version'], managed_games=keys,
                    roots={k: str(v) for k, v in games.items()}, entries=list(entries.values()),
                    manifest=manifest, skipped_files=skipped,
                    rollback_transaction=str(transaction / 'transaction.json') if previous else None)
    transact(root, games, plan, previous, make_state, 'update' if previous else 'install')
    print('Instalado:', manifest['version'])


def uninstall(args, root):
    no_pending(root)
    state = read_state(root)
    if state is None:
        raise RuntimeError('Sem instalação gerenciada nesta pasta.')
    owned, baseline = inventory(state, root)
    games = {k: Path(v).resolve() for k, v in state['roots'].items()}
    plan = [(key[0], key[1], e.inside(games[key[0]], key[1]), baseline.get(key)) for key in owned]
    if args.dry_run:
        print('Restauração original validada:', len(plan), 'arquivos. Nada alterado.')
        return
    transact(root, games, plan, state, lambda *_: None, 'uninstall')
    print('Desinstalado. Arquivos anteriores à primeira instalação restaurados; backups preservados.')


def rollback(args, root):
    no_pending(root)
    state = read_state(root)
    if not state or not state.get('rollback_transaction'):
        raise RuntimeError('Não há atualização anterior para reverter. Use Desinstalar para restaurar os originais.')
    inventory(state, root)
    journal = state_path(root, state['rollback_transaction'])
    record = json.loads(journal.read_text(encoding='utf8'))
    if record['phase'] != 'committed' or record['after_state'] != state or record['before_state'] is None:
        raise RuntimeError('Histórico de atualização incompatível ou alterado.')
    games = {k: Path(v).resolve() for k, v in record['roots'].items()}
    plan = []
    for row in record['changes']:
        target = e.inside(games[row['game']], row['relative'])
        current = e.digest(target.read_bytes()) if target.is_file() else None
        if current != row['after_sha256']:
            raise RuntimeError('Arquivo alterado após a atualização: ' + str(target))
        data = None
        if row['existed']:
            data = state_path(root, row['backup']).read_bytes()
            if e.digest(data) != row['before_sha256']:
                raise RuntimeError('Backup da versão anterior danificado: ' + row['relative'])
        plan.append((row['game'], row['relative'], target, data))
    if args.dry_run:
        print('Retorno validado:', state['version'], '→', record['before_state']['version'], '. Nada alterado.')
        return
    transact(root, games, plan, state, lambda *_: record['before_state'], 'rollback')
    print('Versão restaurada:', record['before_state']['version'])


def recover(args, root):
    pending = root / e.STATE_FOLDER / 'pending.json'
    if not pending.exists():
        raise RuntimeError('Nenhuma operação interrompida foi encontrada.')
    journal = state_path(root, json.loads(pending.read_text())['transaction'])
    record = json.loads(journal.read_text(encoding='utf8'))
    if args.dry_run:
        print('Registro de operação interrompida encontrado:', record['kind'], record['phase'])
        return
    e.ensure_closed()
    if record['phase'] != 'committed':
        _restore(root, record)
        print('Operação interrompida desfeita; estado anterior restaurado.')
    else:
        print('A operação já havia sido concluída. Registro pendente finalizado.')
    pending.unlink()


def installed_manifest(root, packaged):
    no_pending(root)
    state = read_state(root)
    if state and state['version'] != packaged['version']:
        if state.get('manifest'):
            return state['manifest']
        path = e.BUNDLE / 'compatibility' / (state['version'] + '.json')
        if path.is_file():
            return json.loads(path.read_text(encoding='utf8'))
        raise RuntimeError('Use o instalador da versão instalada para verificar os arquivos.')
    return packaged
