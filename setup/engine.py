"""Install, verify or remove the add-on. Python 3.10+, no pip dependencies."""
from pathlib import Path, PurePosixPath
import argparse
import csv
import configparser
import datetime
import hashlib
import io
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from delta import apply
from ssa import resource

BUNDLE = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parents[1])) / 'payload'
STATE_FOLDER = '.ee-gold-customizations'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inside(root, relative):
    part = PurePosixPath(relative)
    if part.is_absolute() or '..' in part.parts or ':' in relative:
        raise ValueError('Caminho inválido no manifesto: ' + relative)
    target = root.joinpath(*part.parts).resolve()
    target.relative_to(root.resolve())
    return target


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, name = tempfile.mkstemp(prefix='.eegc-', dir=str(path.parent))
    try:
        with os.fdopen(handle, 'wb') as stream:
            stream.write(data)
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def ensure_closed():
    if os.name != 'nt':
        return
    for executable in ['Empire Earth.exe', 'EE-AOC.exe']:
        result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq ' + executable, '/FO', 'CSV', '/NH'],
                                capture_output=True, creationflags=0x08000000)
        if result.returncode:
            raise RuntimeError('Não foi possível consultar os processos do Windows.')
        # Image names are ASCII; tasklist messages use the local Windows code page.
        for row in csv.reader(io.StringIO(result.stdout.decode('utf8', errors='replace'))):
            if row and row[0].lower() == executable.lower():
                raise RuntimeError('Feche ' + executable + ' antes de instalar ou desinstalar.')


def folders(args, manifest):
    root = args.root.expanduser().resolve()
    games = {}
    for key, info in manifest['games'].items():
        explicit = args.ee_dir if key == 'ee' else args.aoc_dir
        candidate = explicit.expanduser().resolve() if explicit else root / info['folder']
        if not explicit and (root / info['exe']).is_file():
            candidate = root
        if not (candidate / info['exe']).is_file() and not explicit:
            sibling = root.parent / info['folder']
            if (sibling / info['exe']).is_file():
                candidate = sibling
        if (candidate / info['exe']).is_file():
            games[key] = candidate.resolve()
    if not games:
        raise RuntimeError('Nenhum jogo encontrado. Confira --root, --ee-dir e --aoc-dir.')
    return root, games


def selected(args, games):
    keys = list(games) if args.game == 'both' else [args.game]
    if any(key not in games for key in keys):
        raise RuntimeError('A instalação escolhida não foi encontrada.')
    return keys


def canonical(data, item):
    if item.get('normalize_laa'):
        value = bytearray(data)
        if value[:2] != b'MZ':
            raise ValueError('Executável sem cabeçalho MZ')
        pe = struct.unpack_from('<I', value, 0x3c)[0]
        if value[pe:pe + 4] != b'PE\0\0':
            raise ValueError('Executável sem cabeçalho PE')
        flags = struct.unpack_from('<H', value, pe + 22)[0]
        struct.pack_into('<H', value, pe + 22, flags | 0x20)
        data = bytes(value)
    return data


def original(item, target, game, games):
    if item['source'] == 'file':
        if not target.is_file():
            raise RuntimeError('Arquivo original ausente: ' + str(target))
        data = canonical(target.read_bytes(), item)
        if digest(data) != item['source_sha256']:
            raise RuntimeError('Build de arquivo não suportado: ' + str(target))
        return data
    archives = [game / 'Data/data.ssa']
    if 'ee' in games:
        archives.append(games['ee'] / 'Data/data.ssa')
    for archive in dict.fromkeys(archives):
        data = resource(archive, item['resource'])
        if data is not None and digest(data) == item['source_sha256']:
            return data
    raise RuntimeError('Recurso original incompatível: ' + item['resource'] +
                       '. Ao instalar AoC, informe também a pasta base com --ee-dir.')


def ini_edit(data, options):
    text = data.decode('utf-8-sig')
    lines = text.splitlines()
    section = ''
    found = set()
    sections = set()
    result = []
    def remaining(current):
        for block, key in options:
            if block == current and (block, key) not in found:
                result.append(key + '=' + options[(block, key)])
                found.add((block, key))
    for line in lines:
        block = re.match(r'\s*\[([^]]+)\]', line)
        if block:
            remaining(section)
            section = block[1].lower()
            sections.add(section)
        setting = re.match(r'(\s*)([A-Za-z0-9_]+)(\s*=\s*)(.*?)\s*$', line)
        key = (section, setting[2].lower()) if setting else None
        if key in options:
            line = setting[1] + setting[2] + setting[3] + options[key]
            found.add(key)
        result.append(line)
    remaining(section)
    for section, key in options:
        if (section, key) not in found:
            if section not in sections:
                result.extend(['', '[' + section + ']'])
                sections.add(section)
            remaining(section)
    return ('\n'.join(result) + '\n').encode('utf8')


def build_plan(args, manifest, games):
    plan = []
    skipped = []
    options = {(s, k): v for s, k, v in manifest['required_ini']}
    if args.performance_profile:
        options.update({(s, k): v for s, k, v in manifest['performance_ini']})
    for key in selected(args, games):
        game = games[key]
        dll = game / 'ageofai.dll'
        if dll.is_file() and digest(dll.read_bytes()) not in manifest['supported_ageofai_sha256']:
            raise RuntimeError('DLL Age of AI desconhecida: ' + str(dll))
        for obsolete in ['eeaimod.dll', 'aimod.dll']:
            if (game / obsolete).exists():
                raise RuntimeError('Remova a instalação antiga do Age of AI antes de continuar: ' + obsolete)
        for item in manifest['games'][key]['patches']:
            target = inside(game, item['target'])
            current = target.read_bytes() if target.exists() else None
            if current is not None and digest(current) == item['target_sha256']:
                skipped.append(str(target))
                continue
            if item['source'] == 'archive' and current is not None:
                allowed = [item['source_sha256']] + item.get('accepted_existing_sha256', [])
                if digest(current) not in allowed:
                    raise RuntimeError('Outro mod ou arquivo solto desconhecido: ' + str(target))
            source = original(item, target, game, games)
            patch = inside(BUNDLE, item['patch']).read_bytes()
            if digest(patch) != item['patch_sha256']:
                raise RuntimeError('Patch danificado: ' + item['patch'])
            output = apply(source, patch, item['target_size'])
            if digest(output) != item['target_sha256']:
                raise RuntimeError('Resultado de patch inesperado: ' + item['target'])
            plan.append((key, item['target'], target, output))
        for item in manifest['audio']:
            source = inside(BUNDLE, 'audio/generated/' + item['file'])
            data = source.read_bytes()
            if digest(data) != item['sha256']:
                raise RuntimeError('WAV danificado: ' + item['file'])
            relative = 'Data/Sounds/eevox/' + item['file']
            target = inside(game, relative)
            if target.exists():
                if digest(target.read_bytes()) != item['sha256']:
                    raise RuntimeError('WAV já existente é diferente: ' + str(target))
                skipped.append(str(target))
            else:
                plan.append((key, relative, target, data))
        for item in manifest['runtime']:
            target = inside(game, item['target'])
            data = inside(BUNDLE, item['file']).read_bytes()
            if digest(data) != item['sha256']:
                raise RuntimeError('Componente danificado: ' + item['target'])
            if target.exists():
                current_hash = digest(target.read_bytes())
                if current_hash == item['sha256']:
                    skipped.append(str(target))
                    continue
                allowed = item.get('accepted_existing_sha256', [])
                if current_hash not in allowed:
                    raise RuntimeError('Componente existente desconhecido: ' + str(target))
            plan.append((key, item['target'], target, data))
        relative = 'ageofai/ageofai.ini'
        target = inside(game, relative)
        original_ini = target.read_bytes() if target.is_file() else inside(BUNDLE, 'runtime/default-ageofai.ini').read_bytes()
        data = ini_edit(original_ini, options)
        if not target.is_file() or data != target.read_bytes():
            plan.append((key, relative, target, data))
    return plan, skipped


def install(args, manifest, root, games):
    # Construct and validate every result before writing any file or creating a backup.
    plan, skipped = build_plan(args, manifest, games)
    print('Validação concluída:', len(plan), 'arquivos a alterar;', len(skipped), 'já no estado esperado.')
    if args.dry_run or not plan:
        print('Nenhum arquivo foi alterado.')
        return
    ensure_closed()
    needed = sum(len(data) + (target.stat().st_size if target.exists() else 0) for _, _, target, data in plan) + 64 * 1024 * 1024
    for volume in {Path(target.anchor) for _, _, target, _ in plan}:
        if shutil.disk_usage(volume).free < needed:
            raise RuntimeError('Espaço insuficiente para instalação e backup.')
    state_dir = root / STATE_FOLDER
    active = state_dir / 'installation.json'
    if active.exists():
        raise RuntimeError('Há uma instalação gerenciada. Verifique ou desinstale antes de trocar a versão.')
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    backup_root = state_dir / 'backups' / stamp
    entries = []
    for key, relative, target, data in plan:
        before = target.read_bytes() if target.exists() else None
        backup = inside(backup_root / key, relative)
        if before is not None:
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, backup)
        entries.append(dict(game=key, relative=relative, existed=before is not None,
                            original_sha256=digest(before) if before is not None else None,
                            backup=str(backup), installed_sha256=digest(data)))
    state = dict(version=manifest['version'], roots={k: str(v) for k, v in games.items()},
                 date=stamp, entries=entries, skipped_files=skipped)
    # Write the recovery record before the first mutation.
    atomic(backup_root / 'transaction.json', json.dumps(state, indent=2).encode())
    try:
        for key, relative, target, data in plan:
            atomic(target, data)
        atomic(active, json.dumps(state, indent=2).encode())
    except Exception:
        for entry in reversed(entries):
            target = inside(games[entry['game']], entry['relative'])
            if entry['existed']:
                atomic(target, Path(entry['backup']).read_bytes())
            elif target.exists():
                target.unlink()
        raise
    print('Instalado:', manifest['version'])
    print('Backup e estado:', active)


def verify(args, manifest, games):
    count = 0
    for key in selected(args, games):
        game = games[key]
        dll = game / 'ageofai.dll'
        if not dll.is_file() or digest(dll.read_bytes()) not in manifest['supported_ageofai_sha256']:
            raise RuntimeError('DLL Age of AI ausente ou ainda não verificada: ' + str(dll))
        for item in manifest['games'][key]['patches']:
            path = inside(game, item['target'])
            if not path.is_file() or digest(path.read_bytes()) != item['target_sha256']:
                raise RuntimeError('Diferente do complemento esperado: ' + str(path))
            count += 1
        for item in manifest['runtime']:
            path = inside(game, item['target'])
            if not path.is_file() or digest(path.read_bytes()) != item['sha256']:
                raise RuntimeError('Componente ausente ou diferente: ' + str(path))
            count += 1
        for item in manifest['audio']:
            path = inside(game, 'Data/Sounds/eevox/' + item['file'])
            if not path.is_file() or digest(path.read_bytes()) != item['sha256']:
                raise RuntimeError('Voz ausente ou diferente: ' + str(path))
            count += 1
        settings = configparser.ConfigParser(interpolation=None)
        settings.read(game / 'ageofai/ageofai.ini', encoding='utf-8-sig')
        for section, option, value in manifest['required_ini']:
            if settings.get(section, option, fallback=None) != value:
                raise RuntimeError('Configuração necessária diferente: ' + section + '.' + option)
    print('PASS:', count, 'arquivos do complemento conferidos por SHA-256.')


def uninstall(args, root):
    state_dir = root / STATE_FOLDER
    active = state_dir / 'installation.json'
    if not active.exists():
        raise RuntimeError('Sem instalação gerenciada neste --root. Alterações manuais não são adotadas.')
    state = json.loads(active.read_text(encoding='utf8'))
    targets = []
    for entry in state['entries']:
        game = Path(state['roots'][entry['game']]).resolve()
        target = inside(game, entry['relative'])
        if not args.force and (not target.exists() or digest(target.read_bytes()) != entry['installed_sha256']):
            raise RuntimeError('Arquivo alterado depois da instalação: ' + str(target) +
                               '. Preserve sua edição e restaure a versão instalada antes de desinstalar.')
        if entry['existed']:
            backup = Path(entry['backup']).resolve()
            backup.relative_to(state_dir.resolve())
            if digest(backup.read_bytes()) != entry['original_sha256']:
                raise RuntimeError('Backup ausente ou danificado: ' + str(backup))
        targets.append((entry, target))
    if args.dry_run:
        print('Restauração validada:', len(targets), 'arquivos. Nada alterado.')
        return
    ensure_closed()
    for entry, target in reversed(targets):
        if entry['existed']:
            atomic(target, Path(entry['backup']).read_bytes())
        elif target.exists():
            target.unlink()
    history = state_dir / ('uninstalled-' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f') + '.json')
    active.replace(history)
    print('Desinstalado. Backups preservados em', state_dir)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['install', 'verify', 'uninstall'])
    parser.add_argument('--root', type=Path, required=True, help='Raiz da coleção ou de um dos jogos')
    parser.add_argument('--ee-dir', type=Path)
    parser.add_argument('--aoc-dir', type=Path)
    parser.add_argument('--game', choices=['ee', 'aoc', 'both'], default='both')
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--performance-profile', action='store_true')
    parser.add_argument('--force', action='store_true', help='Desinstala apesar de mudanças posteriores nos arquivos')
    args = parser.parse_args()
    manifest = json.loads((BUNDLE / 'manifest.json').read_text(encoding='utf8'))
    if args.action == 'uninstall':
        uninstall(args, args.root.expanduser().resolve())
        return
    root, games = folders(args, manifest)
    if args.action == 'install':
        install(args, manifest, root, games)
    else:
        verify(args, manifest, games)


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, RuntimeError, AssertionError, IndexError, KeyError) as error:
        print('ERRO:', error, file=sys.stderr)
        raise SystemExit(1)
