"""Build the full offline Windows wizard from the documented development workspace.

Run with a build-only environment containing PyInstaller and bsdiff4. The game
files are read only. No original executable, SSA or full database is packaged.
"""
from pathlib import Path
import argparse
import hashlib
import importlib.metadata
import json
import shutil
import subprocess
import sys
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', type=Path, required=True)
    parser.add_argument('--game-root', type=Path, required=True)
    args = parser.parse_args()
    import bsdiff4
    w = args.workspace.resolve()
    r = Path(__file__).resolve().parents[1]
    import runpy
    package_version = runpy.run_path(str(r / 'setup/version.py'))['VERSION']
    previous_path = r / 'setup/manifest.json'
    if previous_path.exists():
        previous_manifest = json.loads(previous_path.read_text(encoding='utf8'))
        if previous_manifest['version'] != package_version:
            previous_version = tuple(int(p) for p in previous_manifest['version'].split('.'))
            if tuple(int(p) for p in package_version.split('.')) < previous_version:
                raise RuntimeError('A versão de build não pode retroceder.')
            compatibility = r / 'setup/compatibility' / (previous_manifest['version'] + '.json')
            compatibility.parent.mkdir(parents=True, exist_ok=True)
            if not compatibility.exists():
                compatibility.write_bytes(previous_path.read_bytes())
    g = args.game_root.resolve()
    source = w / 'work/ageofai-update-00166b37'
    upstream_commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=source, text=True).strip()
    assert upstream_commit == '00166b3715e0dd40fb9b91caa3e5bdd9b4685e69', 'Unvalidated upstream revision'
    stage = w / 'work/setup-build'
    payload = stage / 'payload'
    payload.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(r / 'installer'))
    from ssa import resource
    from install import canonical
    sha = lambda b: hashlib.sha256(b).hexdigest()
    def put(relative, data):
        target = payload / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        return target
    old = json.loads((r / 'installer/manifest.json').read_text(encoding='utf8'))
    snapshot = json.loads((r / 'reports/installation-manifest.json').read_text())
    for row in snapshot['files']:
        assert sha((g / row['path']).read_bytes()) == row['sha256'], row['path']
    manifest = dict(version=package_version, state_format=2, update_policy='manual-github-download', format='BSDIFF40', upstream_commit=upstream_commit,
                    required_ini=old['required_ini'], performance_ini=old['performance_ini'],
                    supported_ageofai_sha256=dict(old['supported_ageofai_sha256']), games={}, runtime=[],
                    audio=json.loads((r / 'audio/manifest.json').read_text()) +
                          json.loads((r / 'audio/citizens-expansion-manifest.json').read_text()))
    robot_audio = json.loads((r / 'audio/robot-citizens-manifest.json').read_text())
    manifest['audio'] += [dict(row, games=['aoc']) for row in robot_audio]
    dll = (source / 'dll/ageofai.dll').read_bytes()
    installed_dlls = {row['sha256'] for row in snapshot['files'] if row['path'].endswith('/ageofai.dll')}
    assert len(installed_dlls) == 1 and sha(dll) in installed_dlls, 'Source DLL differs from the validated installation snapshot'
    manifest['supported_ageofai_sha256'][sha(dll)] = '00166b37 + New Horizons extension'
    menus = {Path(x['path']).name: Path(x['backup']) for x in json.loads((w / 'work/menu-patch-manifest.json').read_text())}
    starts = {Path(x['path']): Path(x['backup']) for x in json.loads((w / 'work/start-units-manifest.json').read_text()) if x['path'].endswith('.rmv')}
    for key, folder, exe in [('ee', 'Empire Earth', 'Empire Earth.exe'),
                              ('aoc', 'Empire Earth - The Art of Conquest', 'EE-AOC.exe')]:
        game = g / folder
        patches = []
        def add(target, before, kind, resource_name=None, laa=False):
            before = canonical(before, dict(normalize_laa=laa))
            after = (game / target).read_bytes()
            if before == after:
                return
            delta = bsdiff4.diff(before, after)
            assert bsdiff4.patch(before, delta) == after
            name = f'patches/{key}-{len(patches):02d}.bsdiff'
            put(name, delta)
            item = dict(target=target, source=kind, source_sha256=sha(before), target_sha256=sha(after),
                        target_size=len(after), patch=name, patch_sha256=sha(delta))
            if resource_name:
                item['resource'] = resource_name
            if laa:
                item['normalize_laa'] = True
            patches.append(item)
        add(exe, menus[exe].read_bytes(), 'file', laa=True)
        if key == 'ee':
            original = g / 'backup-new-horizons-medical-20261214-223538/files' / folder / 'Language.dll'
            if not original.exists():
                original = w / 'work/release-baseline/ee/Language.dll'
            add('Language.dll', original.read_bytes(), 'file')
        if key == 'aoc':
            original = g / 'backup-elite-department-20261212-123303' / folder / 'Language.dll'
            if not original.exists():
                original = w / 'work/release-baseline/aoc/Language.dll'
            add('Language.dll', original.read_bytes(), 'file')
        for path, backup in starts.items():
            if path.is_relative_to(game):
                add(path.relative_to(game).as_posix(), backup.read_bytes(), 'file')
        for path in sorted((game / 'Data/db').glob('*.dat')):
            name = 'db\\' + path.name
            before = resource(game / 'Data/data.ssa', name)
            if before is None:
                before = resource(g / 'Empire Earth/Data/data.ssa', name)
            assert before is not None, (key, name)
            add('Data/db/' + path.name, before, 'archive', resource_name=name)
        manifest['games'][key] = dict(folder=folder, exe=exe, patches=patches)
    # Runtime data comes only from the pinned source tree, not local logs/user files.
    runtime = {}
    for name in ['ageofai.dll', 'ageofai_config.exe', 'ageofai_check.exe']:
        runtime[name] = (source / 'dll' / name).read_bytes()
    for path in (source / 'config').rglob('*'):
        if path.is_file() and path.name != 'ageofai.ini':
            runtime['ageofai/' + path.relative_to(source / 'config').as_posix()] = path.read_bytes()
    # Original circular command icons are required by the modified DLL in each selected game.
    icons = json.loads((r / 'assets/ui/citizen-initiative/manifest.json').read_text())
    assert len(icons) == 27
    for icon in icons:
        data = (r / 'assets/ui/citizen-initiative' / icon['file']).read_bytes()
        assert sha(data) == icon['sha256'] and len(data) == icon['bytes']
        runtime['Data/Textures/eegc/' + icon['file']] = data
    for target in ['Data/Models/nh_ambulance_classic.cem', 'Data/Models/nh_ambulance_future.cem', 'Data/Textures/nh_ambulance_palette.sst', 'Data/Textures/but_nh_ambulance_classic.sst', 'Data/Textures/but_nh_ambulance_future.sst']:
        data = (g / 'Empire Earth' / target).read_bytes()
        assert data == (g / 'Empire Earth - The Art of Conquest' / target).read_bytes()
        runtime[target] = data
    runtime['ageofai/changelog.md'] = (source / 'docs/changelog.md').read_bytes()
    runtime['ageofai/LICENSE.txt'] = (source / 'LICENSE').read_bytes()
    runtime['ageofai/LICENSE-EXCEPTION.txt'] = (source / 'LICENSE-EXCEPTION').read_bytes()
    runtime['ageofai/licenses/Customizations-GPL-3.txt'] = (r / 'installer/LICENSE.txt').read_bytes()
    runtime['ageofai/licenses/Customizations-exception.txt'] = (r / 'installer/LICENSE-EXCEPTION.txt').read_bytes()
    runtime['ageofai/licenses/ZLIB-LICENSE.txt'] = (r / 'installer/vendor/ZLIB-LICENSE.txt').read_bytes()
    runtime['ageofai/licenses/Gold-Customizations-LICENSE.txt'] = (r / 'LICENSE').read_bytes()
    runtime['ageofai/licenses/Gold-Customizations-NOTICE.md'] = (r / 'NOTICE.md').read_bytes()
    runtime['ageofai/licenses/Python-LICENSE.txt'] = (Path(sys.base_prefix) / 'LICENSE.txt').read_bytes()
    pyinstaller = importlib.metadata.distribution('pyinstaller')
    for entry in pyinstaller.files:
        if str(entry).replace('\\', '/').endswith('licenses/COPYING.txt'):
            runtime['ageofai/licenses/PyInstaller-COPYING.txt'] = Path(pyinstaller.locate_file(entry)).read_bytes()
    for name in ['Tcl', 'Tk']:
        candidates = list((Path(sys.base_prefix) / 'tcl').glob(('tk*' if name == 'Tk' else 'tcl*') + '/license.terms'))
        if not candidates and name == 'Tcl':
            candidates = list((Path(sys.base_prefix) / 'lib').glob('tcl*/license.terms'))
        if candidates:
            runtime['ageofai/licenses/' + name + '-license.terms'] = candidates[0].read_bytes()
    for path in (r / 'setup/licenses').glob('*'):
        if path.is_file():
            runtime['ageofai/licenses/' + path.name] = path.read_bytes()
    # Supply complete corresponding sources, including the modified C files and build scripts.
    source_zip = stage / 'ageofai-corresponding-source.zip'
    paths = subprocess.check_output(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=source).decode().split('\0')
    with zipfile.ZipFile(source_zip, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for relative in sorted(set(paths)):
            path = source / relative
            if not relative or not path.is_file() or path.suffix.lower() in ['.exe', '.dll', '.ssa', '.dat', '.ees', '.scn']:
                continue
            assert not relative.startswith('local/')
            z.write(path, 'ageofai-source/' + relative)
        z.writestr('BUILD-CUSTOMIZATIONS.txt',
                   'Upstream ' + upstream_commit + ' plus the Empire Earth: New Horizons extension.\n'
                   'This archive contains the exact modified sources, generated headers, config and tests.\n'
                   'Build with llvm-mingw 20261202, i686-w64-mingw32-clang and Python:\n'
                   'CC=/path/to/i686-w64-mingw32-clang PY=/path/to/python sh build.sh\n'
                   'See docs/development.md; toolchains and proprietary game data are not included.\n')
    runtime['ageofai/source/ageofai-corresponding-source.zip'] = source_zip.read_bytes()
    custom_zip = stage / 'customizations-installer-source.zip'
    with zipfile.ZipFile(custom_zip, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for directory in ['setup', 'installer', 'tools', 'tests', 'docs', 'catalogs', 'archive/source/gold-mining', 'archive/source/gold-initiative', 'archive/source/circular-initiative', 'archive/source/new-horizons-7e6164b', 'archive/source/new-horizons-00166b37', 'assets/ui/citizen-initiative', 'assets/ambulance', 'archive/source/new-horizons-medical-7e6164b', 'archive/development/medical-update']:
            for path in sorted((r / directory).rglob('*')):
                if path.is_file() and '__pycache__' not in path.parts and path.suffix != '.pyc' and path != r / 'setup/manifest.json':
                    z.write(path, path.relative_to(r).as_posix())
        for relative in ['INSTALL.md', 'README.md', 'LICENSE', 'LICENSE-EXCEPTION', 'NOTICE.md', 'CONTRIBUTING.md', 'CHANGELOG.md',
                         'README.pt-BR.md', 'INSTALL.pt-BR.md', 'CONTRIBUTING.pt-BR.md', 'NOTICE.pt-BR.md', 'CHANGELOG.pt-BR.md',
                         'archive/scripts/create_circle_icons.ps1', 'archive/scripts/package_circle_icons.ps1']:
            z.write(r / relative, relative)
    runtime['ageofai/source/customizations-installer-source.zip'] = custom_zip.read_bytes()
    with zipfile.ZipFile(w / 'work/ageofai-v02-baseline.zip') as v02:
        old_files = {n: sha(v02.read(n)) for n in v02.namelist() if not n.endswith('/')}
    previous_runtime = {}
    for compatibility in sorted((r / 'setup/compatibility').glob('*.json')):
        put('compatibility/' + compatibility.name, compatibility.read_bytes())
        for row in json.loads(compatibility.read_text(encoding='utf8'))['runtime']:
            previous_runtime.setdefault(row['target'], set()).add(row['sha256'])
            if row['target'] == 'ageofai.dll':
                manifest['supported_ageofai_sha256'][row['sha256']] = 'Gold Customizations ' + compatibility.stem
    for target, data in sorted(runtime.items()):
        name = 'runtime/' + target
        put(name, data)
        accepted = []
        if target == 'ageofai.dll':
            accepted = list(manifest['supported_ageofai_sha256'])
        if target in old_files:
            accepted.append(old_files[target])
        accepted.extend(previous_runtime.get(target, []))
        # Accept only known upstream versions; user-modified scripts are protected.
        upstream = w / 'work/ageofai-source'
        candidate = upstream / ('dll/' + target if '/' not in target else 'config/' + target.removeprefix('ageofai/'))
        if candidate.is_file():
            accepted.append(sha(candidate.read_bytes()))
        manifest['runtime'].append(dict(target=target, file=name, sha256=sha(data), bytes=len(data), accepted_existing_sha256=sorted(set(accepted))))
    put('runtime/default-ageofai.ini', (source / 'config/ageofai.ini').read_bytes())
    for row in manifest['audio']:
        data = (r / 'audio/generated' / row['file']).read_bytes()
        assert sha(data) == row['sha256']
        put('audio/generated/' + row['file'], data)
    put('manifest.json', (json.dumps(manifest, indent=2, ensure_ascii=False) + '\n').encode())
    shutil.copy2(payload / 'manifest.json', r / 'setup/manifest.json')
    count = sum(len(info['patches']) for info in manifest['games'].values())
    print('Prepared', count, 'patches,', len(runtime), 'runtime files,', len(manifest['audio']), 'WAVs', flush=True)
    subprocess.run([sys.executable, '-m', 'PyInstaller', '--noconfirm', '--clean', '--onefile', '--windowed',
                    '--name', 'EmpireEarthNewHorizons-Setup-' + package_version, '--noupx',
                    '--paths', str(r / 'installer'), '--paths', str(r / 'setup'),
                    '--add-data', str(payload) + ';payload', '--distpath', str(w / 'outputs/windows-setup'),
                    '--workpath', str(stage / 'pyinstaller'), '--specpath', str(stage),
                    str(r / 'setup/launcher.py')], check=True)
    exe = w / ('outputs/windows-setup/EmpireEarthNewHorizons-Setup-' + package_version + '.exe')
    report = dict(version=package_version, file=exe.name, bytes=exe.stat().st_size, sha256=sha(exe.read_bytes()),
                  patches=count, voices=len(manifest['audio']), voices_per_game={key: sum(key in row.get('games', ['ee', 'aoc']) for row in manifest['audio']) for key in ['ee', 'aoc']}, circular_icon_files=len(icons), runtime_files=len(runtime), offline=True, python_required_on_target=False,
                  corresponding_source_embedded=True, unsigned=True, supports_manual_updates=True, state_format=2,
                  network_update_checks=False)
    (r / 'reports/windows-setup-build.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf8')
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
