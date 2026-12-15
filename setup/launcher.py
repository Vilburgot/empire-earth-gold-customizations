"""Windows wizard and automation entry point for Empire Earth: New Horizons."""
from pathlib import Path
import argparse
import contextlib
import io
import json
import os
import queue
import sys
import threading
import traceback

# The legacy pure-Python delta/SSA readers are shared; the frozen 1.1 installer is not changed.
if not getattr(sys, 'frozen', False):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'installer'))
import engine

from version import VERSION
import maintenance


def execute(action, root, game='both', performance=False, dry_run=False):
    args = argparse.Namespace(root=Path(root), ee_dir=None, aoc_dir=None, game=game,
                              performance_profile=performance, dry_run=dry_run, force=False)
    log = io.StringIO()
    result = dict(action=action, version=VERSION, passed=False, dry_run=dry_run)
    try:
        with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
            manifest = json.loads((engine.BUNDLE / 'manifest.json').read_text(encoding='utf8'))
            if action == 'uninstall':
                engine.uninstall(args, args.root.expanduser().resolve())
            elif action in ['rollback', 'recover']:
                getattr(maintenance, action)(args, args.root.expanduser().resolve())
            else:
                resolved, games = engine.folders(args, manifest)
                if action == 'install':
                    engine.install(args, manifest, resolved, games)
                elif action == 'update':
                    maintenance.install(args, manifest, resolved, games, require_existing=True)
                elif action == 'verify':
                    manifest = maintenance.installed_manifest(resolved, manifest)
                    state = maintenance.read_state(resolved)
                    if args.game == 'both' and state:
                        keys = state.get('managed_games', sorted({r['game'] for r in state['entries']}))
                        games = {k: games[k] for k in keys}
                    engine.verify(args, manifest, games)
                else:
                    raise ValueError('Operação desconhecida.')
        result['passed'] = True
    except Exception as error:
        result['error'] = str(error)
        result['traceback'] = traceback.format_exc()
    result['log'] = log.getvalue()
    return result


def discover():
    candidates = [Path(r'C:\Games\GOG\Empire Earth Gold'), Path(r'C:\GOG Games\Empire Earth Gold'),
                  Path(r'C:\Program Files (x86)\GOG Galaxy\Games\Empire Earth Gold'),
                  Path.cwd(), Path(sys.executable).parent]
    try:
        import winreg
        for view in [winreg.KEY_WOW64_32KEY, winreg.KEY_WOW64_64KEY]:
            for hive in [winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER]:
                try:
                    with winreg.OpenKey(hive, r'SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall',
                                        0, winreg.KEY_READ | view) as parent:
                        for i in range(winreg.QueryInfoKey(parent)[0]):
                            try:
                                with winreg.OpenKey(parent, winreg.EnumKey(parent, i)) as key:
                                    name = winreg.QueryValueEx(key, 'DisplayName')[0]
                                    if 'empire earth' in name.lower():
                                        candidates.append(Path(winreg.QueryValueEx(key, 'InstallLocation')[0]))
                            except OSError:
                                continue
                except OSError:
                    continue
    except ImportError:
        pass
    for path in candidates:
        if (path / 'Empire Earth/Empire Earth.exe').is_file() or (path / 'Empire Earth.exe').is_file() or (path / 'EE-AOC.exe').is_file():
            return str(path)
    return str(candidates[0])


def wizard(self_test=False):
    import tkinter as tk
    from tkinter import ttk, filedialog, messagebox
    app = tk.Tk()
    app.title('Empire Earth: New Horizons — instalação ' + VERSION)
    app.geometry('850x760')
    app.minsize(800, 720)
    app.configure(bg='#f3f1ea')
    style = ttk.Style(app)
    if 'vista' in style.theme_names():
        style.theme_use('vista')
    frame = ttk.Frame(app, padding=24)
    frame.pack(fill='both', expand=True)
    ttk.Label(frame, text='Uma nova vida para Empire Earth', font=('Segoe UI', 21, 'bold')).pack(anchor='w')
    ttk.Label(frame, text='Empire Earth: New Horizons ' + VERSION + ' · Age of AI 0.3-dev com extensão do projeto',
              font=('Segoe UI', 10)).pack(anchor='w', pady=(6, 16))
    ttk.Label(frame, text='Instala tudo sobre uma cópia inglesa GOG compatível do jogo.\n'
              'Updates manuais: baixe o próximo EXE no GitHub e abra sobre esta instalação.', wraplength=740).pack(anchor='w')
    features = ('250 cidadãos iniciais · 1.000 pontos de civilização · 220 falas no base · 226 arquivos no AoC\n'
                'Ambulance no Hospital · transportes · Elite Units Department no AoC\n'
                'Rock Thrower minerador animado · mineração 12/16 · Initiative e Search Range')
    ttk.Label(frame, text=features, wraplength=740).pack(anchor='w', pady=14)
    ttk.Label(frame, text='Pasta da coleção Gold ou de um dos jogos:').pack(anchor='w')
    installed_label = tk.StringVar(value='')
    ttk.Label(frame, textvariable=installed_label).pack(anchor='w', pady=(4, 0))
    row = ttk.Frame(frame)
    row.pack(fill='x', pady=(5, 10))
    location = tk.StringVar(value=discover())
    def refresh_version(*_):
        try:
            state = maintenance.read_state(Path(location.get()).expanduser().resolve())
            value = state['version'] if state else 'não gerenciada'
            interrupted = (Path(location.get()) / engine.STATE_FOLDER / 'pending.json').exists()
            installed_label.set('Instalada: ' + value + '   →   Pacote: ' + VERSION + (' · recuperação pendente' if interrupted else ''))
        except Exception:
            installed_label.set('Não foi possível ler o estado desta pasta.')
    location.trace_add('write', refresh_version)
    refresh_version()
    entry = ttk.Entry(row, textvariable=location)
    entry.pack(side='left', fill='x', expand=True)
    def browse():
        selected = filedialog.askdirectory(parent=app, title='Selecione a pasta do Empire Earth Gold')
        if selected:
            location.set(selected)
    browse_button = ttk.Button(row, text='Procurar…', command=browse)
    browse_button.pack(side='left', padx=(8, 0))
    option_row = ttk.Frame(frame)
    option_row.pack(fill='x')
    ttk.Label(option_row, text='Instalar em:').pack(side='left')
    choices = ['Jogos encontrados', 'Somente Empire Earth', 'Somente Art of Conquest']
    choice = ttk.Combobox(option_row, values=choices, state='readonly', width=26)
    choice.current(0)
    choice.pack(side='left', padx=8)
    performance = tk.BooleanVar(value=False)
    performance_button = ttk.Checkbutton(frame, text='Aplicar também o perfil opcional de efeitos reduzidos', variable=performance)
    performance_button.pack(anchor='w', pady=(10, 0))
    ttk.Label(frame, text='Feche os jogos. Instale ou atualize sem perder o backup original. Voltar versão desfaz o último update.\n'
              'Nenhuma versão é buscada ou baixada automaticamente. Não inclui o jogo original.',
              wraplength=740).pack(anchor='w', pady=12)
    buttons_row = ttk.Frame(frame)
    buttons_row.pack(fill='x')
    messages = queue.Queue()
    buttons = []
    busy = False
    status = tk.StringVar(value='Escolha a pasta e clique em Conferir compatibilidade.')
    def set_busy(value):
        nonlocal busy
        busy = value
        for button in buttons + [browse_button, entry, performance_button]:
            button.configure(state='disabled' if value else 'normal')
        choice.configure(state='disabled' if value else 'readonly')
        if value:
            progress.start(12)
        else:
            progress.stop()
    def start(action, dry_run=False):
        if busy:
            return
        if not location.get().strip():
            messagebox.showerror('Pasta necessária', 'Selecione a pasta do jogo.', parent=app)
            return
        if action == 'install' and not dry_run:
            if not messagebox.askyesno('Instalar ou atualizar o pacote?',
                    'O pacote será instalado ou atualizado nos jogos escolhidos, com backup da versão anterior.\n\n'
                    'Será criado um backup dos arquivos substituídos. Continuar?', parent=app):
                return
        if action in ['rollback', 'recover']:
            text = 'Restaurar a versão anterior ao último update?' if action == 'rollback' else 'Desfazer a operação interrompida e restaurar seu estado anterior?'
            if not messagebox.askyesno('Recuperação', text, parent=app):
                return
        if action == 'uninstall':
            if not messagebox.askyesno('Restaurar a instalação anterior?',
                    'A operação restaura o backup e remove os arquivos adicionados por este instalador.\n'
                    'Alterações feitas depois da instalação serão protegidas. Continuar?', parent=app):
                return
        root = location.get().strip()
        game = ['both', 'ee', 'aoc'][choice.current()]
        reduced = performance.get()
        set_busy(True)
        status.set('Conferindo arquivos…' if dry_run else 'Processando… aguarde o término.')
        def worker():
            messages.put(execute(action, root, game, reduced, dry_run))
        threading.Thread(target=worker, daemon=True).start()
    for index, (title, action, dry_run) in enumerate([('Conferir compatibilidade', 'install', True), ('Instalar / atualizar', 'install', False),
                                    ('Verificar instalação', 'verify', False), ('Voltar versão', 'rollback', False),
                                    ('Desinstalar', 'uninstall', False), ('Recuperar operação', 'recover', False)]):
        button = ttk.Button(buttons_row, text=title, command=lambda a=action, d=dry_run: start(a, d))
        button.grid(row=index // 3, column=index % 3, sticky='ew', padx=(0, 8), pady=(0, 6))
        buttons_row.columnconfigure(index % 3, weight=1)
        buttons.append(button)
    progress = ttk.Progressbar(frame, mode='indeterminate')
    progress.pack(fill='x', pady=(14, 6))
    ttk.Label(frame, textvariable=status, wraplength=740).pack(anchor='w')
    log = tk.Text(frame, height=9, wrap='word', font=('Consolas', 9), state='disabled')
    log.pack(fill='both', expand=True, pady=(10, 8))
    ttk.Label(frame, text='Projeto de Vilburgot · Age of AI por Grille e colaboradores · assistência de desenvolvimento: Codex',
              wraplength=740, font=('Segoe UI', 9)).pack(anchor='w')
    ttk.Label(frame, text='Software livre: licenças e fontes correspondentes acompanham o pacote e são instalados em ageofai/licenses e ageofai/source.',
              wraplength=740, font=('Segoe UI', 9)).pack(anchor='w', pady=(4, 0))
    def poll():
        try:
            result = messages.get_nowait()
        except queue.Empty:
            app.after(100, poll)
            return
        set_busy(False)
        refresh_version()
        log.configure(state='normal')
        log.insert('end', result['log'] + ('\nERRO: ' + result['error'] if not result['passed'] else '') + '\n')
        log.see('end')
        log.configure(state='disabled')
        status.set('Concluído com sucesso.' if result['passed'] else 'Operação interrompida. Consulte o detalhe abaixo.')
        if result['passed'] and result['action'] == 'install' and not result['dry_run']:
            messagebox.showinfo('Instalação concluída', 'Abra o jogo pelo atalho que você já utiliza.\n'
                                'O backup fica em .ee-gold-customizations na pasta escolhida.', parent=app)
        app.after(100, poll)
    app.after(100, poll)
    def close():
        if busy:
            messagebox.showinfo('Operação em andamento', 'Aguarde o término antes de fechar.', parent=app)
        else:
            app.destroy()
    app.protocol('WM_DELETE_WINDOW', close)
    if self_test:
        app.update_idletasks()
        assert len(buttons) == 6 and choice.current() == 0
        assert all(button.cget('command') for button in buttons)
        set_busy(True)
        assert str(entry.cget('state')) == 'disabled'
        set_busy(False)
        assert str(choice.cget('state')) == 'readonly'
        app.after(300, app.destroy)
    app.mainloop()
    return dict(passed=True, version=VERSION, gui_constructed=True, gui_busy_state_checked=self_test)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--action', choices=['install', 'update', 'verify', 'uninstall', 'rollback', 'recover'])
    parser.add_argument('--root')
    parser.add_argument('--game', choices=['ee', 'aoc', 'both'], default='both')
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--performance-profile', action='store_true')
    parser.add_argument('--report-json', type=Path)
    parser.add_argument('--self-test-gui', action='store_true', help=argparse.SUPPRESS)
    if not getattr(sys, 'frozen', False):
        parser.add_argument('--payload', type=Path, help='Development bundle directory')
    args = parser.parse_args()
    if getattr(args, 'payload', None):
        engine.BUNDLE = args.payload.resolve()
    if args.action:
        if not args.root:
            parser.error('--action requires --root')
        result = execute(args.action, args.root, args.game, args.performance_profile, args.dry_run)
    else:
        result = wizard(args.self_test_gui)
    if args.report_json:
        args.report_json.parent.mkdir(parents=True, exist_ok=True)
        args.report_json.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding='utf8')
    if sys.stdout:
        print(json.dumps(result, ensure_ascii=False))
    return 0 if result['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
