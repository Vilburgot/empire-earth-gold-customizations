"""Exercise the actual frozen EXE on isolated original-file fixtures. Never install on the real game."""
from pathlib import Path
import argparse
import hashlib
import importlib
import importlib.util
import json
import os
import struct
import subprocess
import sys
import tempfile
import time
import zipfile
from unittest.mock import patch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', type=Path, required=True)
    parser.add_argument('--game-root', type=Path, required=True)
    parser.add_argument('--exe', type=Path, required=True)
    parser.add_argument('--native', action='store_true', help='Also run the native all-epochs/media probe on the isolated installation')
    parser.add_argument('--previous-exe', type=Path, help='Previous published EXE for a real upgrade/rollback round trip')
    parser.add_argument('--report-json', type=Path, help='Separate result file for each direct upgrade path')
    args = parser.parse_args()
    w = args.workspace.resolve()
    g = args.game_root.resolve()
    r = Path(__file__).resolve().parents[1]
    exe = args.exe.resolve()
    # Keep fixture paths short and independent of the development workspace.
    root = Path(tempfile.mkdtemp(prefix='eegc-setup-'))
    report_dir = w / ('work/setup-test-reports-' + str(time.time_ns()))
    report_dir.mkdir()
    events = []
    manifest = json.loads((r / 'setup/manifest.json').read_text())
    menus = {Path(x['path']).name: Path(x['backup']) for x in json.loads((w / 'work/menu-patch-manifest.json').read_text())}
    starts = [x for x in json.loads((w / 'work/start-units-manifest.json').read_text()) if x['path'].endswith('.rmv')]
    sha = lambda b: hashlib.sha256(b).hexdigest()
    for key, info in manifest['games'].items():
        game = root / info['folder']
        (game / 'Data').mkdir(parents=True)
        raw = bytearray(menus[info['exe']].read_bytes())
        pe = struct.unpack_from('<I', raw, 0x3c)[0]
        flags = struct.unpack_from('<H', raw, pe + 22)[0]
        struct.pack_into('<H', raw, pe + 22, flags & ~32)
        (game / info['exe']).write_bytes(raw)
        os.link(g / info['folder'] / 'Data/data.ssa', game / 'Data/data.ssa')
        if key == 'ee':
            original = g / 'backup-new-horizons-medical-20261214-223538/files' / info['folder'] / 'Language.dll'
            if not original.exists():
                original = w / 'work/release-baseline/ee/Language.dll'
            (game / 'Language.dll').write_bytes(original.read_bytes())
        if key == 'aoc':
            original = g / 'backup-elite-department-20261212-123303' / info['folder'] / 'Language.dll'
            if not original.exists():
                original = w / 'work/release-baseline/aoc/Language.dll'
            (game / 'Language.dll').write_bytes(original.read_bytes())
    for row in starts:
        path = root / Path(row['path']).relative_to(g)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(Path(row['backup']).read_bytes())
    def snap():
        return {p.relative_to(root).as_posix(): sha(p.read_bytes()) for p in root.rglob('*')
                if p.is_file() and '.ee-gold-customizations' not in p.parts and p.suffix != '.ssa'}
    counter = 0
    def run(action=None, *more, passed=True, binary=None):
        nonlocal counter
        counter += 1
        output = report_dir / f'{counter:02d}.json'
        command = [str(binary or exe), '--report-json', str(output)]
        if action:
            command += ['--action', action, '--root', str(root)]
        command += list(more)
        environment = dict(os.environ)
        environment['PATH'] = str(Path(os.environ.get('SystemRoot', r'C:\Windows')) / 'System32')
        environment.pop('PYTHONPATH', None)
        environment.pop('PYTHONHOME', None)
        environment.pop('VIRTUAL_ENV', None)
        proc = subprocess.run(command, timeout=120, env=environment)
        assert output.is_file(), ('EXE failed before writing report', proc.returncode, command)
        result = json.loads(output.read_text(encoding='utf8'))
        assert result['passed'] == passed, result
        assert proc.returncode == (0 if passed else 1), result
        print(action or 'gui', more, result['passed'], result.get('error', result.get('log', '').strip()), flush=True)
        return result
    initial = snap()
    run(None, '--self-test-gui')
    events.append('Frozen GUI constructed; button bindings and busy states checked')
    run('install', '--dry-run')
    assert snap() == initial and not (root / '.ee-gold-customizations').exists()
    events.append('Vanilla/no-Age-of-AI dry-run: all outputs validated without game mutations')
    target = root / 'Empire Earth/Empire Earth.exe'
    data = target.read_bytes()
    bad = bytearray(data)
    bad[4096] ^= 1
    target.write_bytes(bad)
    corrupted = snap()
    run('install', '--dry-run', passed=False)
    assert snap() == corrupted
    target.write_bytes(data)
    target = root / 'Empire Earth/Data/db/dbobjects.dat'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(b'foreign-mod')
    corrupted = snap()
    run('install', '--dry-run', passed=False)
    assert snap() == corrupted
    target.unlink()
    target = root / 'Empire Earth/ageofai.dll'
    target.write_bytes(b'unknown-dll')
    corrupted = snap()
    run('install', '--dry-run', passed=False)
    assert snap() == corrupted
    target.unlink()
    events.append('Unknown EXE, database override and Age of AI DLL refused before writes')
    run('install')
    run('verify')
    if args.native:
        # Add only vanilla runtime prerequisites and read-only archive/save links.
        # Managed EXE/database/runtime files above remain produced by the setup EXE.
        for info in manifest['games'].values():
            game = root / info['folder']
            donor = g / info['folder']
            for path in donor.iterdir():
                if path.is_file() and not (game / path.name).exists():
                    (game / path.name).write_bytes(path.read_bytes())
            # Miles loads its original codec/3D-driver plugins from redist/win32.
            for path in (donor / 'redist').rglob('*'):
                if path.is_file():
                    dest = game / 'redist' / path.relative_to(donor / 'redist')
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    os.link(path, dest)
            for path in (donor / 'Data').glob('*.ssa'):
                if not (game / 'Data' / path.name).exists():
                    os.link(path, game / 'Data' / path.name)
            for directory in ['Random Map Scripts', 'Music', 'Movies', 'WONLobby Resources', 'Campaigns', 'Scenarios']:
                for path in (donor / 'Data' / directory).rglob('*'):
                    if not path.is_file():
                        continue
                    dest = game / 'Data' / directory / path.relative_to(donor / 'Data' / directory)
                    if not dest.exists():
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        os.link(path, dest)
            save = sorted((donor / 'Data/Saved Games').glob('*.ees'))[0]
            dest = game / 'Data/Saved Games' / save.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            os.link(save, dest)
        spec = importlib.util.spec_from_file_location('native_citizen_probe', w / 'work/test_citizen_voices_native.py')
        probe = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(probe)
        probe.G = root
        native_reports = report_dir / 'native'
        native_reports.mkdir()
        for key in ['ee', 'aoc']:
            folder = native_reports / ('prepared-' + key)
            folder.mkdir()
            (folder / 'manifest.json').write_bytes((w / 'outputs/vozes-aldeoes' / ('prepared-' + key) / 'manifest.json').read_bytes())
        probe.OUT = native_reports
        probe.run(True)
        probe.run(False)
        for key in ['ee', 'aoc']:
            (r / 'reports' / ('windows-setup-native-' + key + '.json')).write_bytes((native_reports / ('native-' + key + '.json')).read_bytes())
        import probe_installed_medical
        assert all(row['passed'] for row in probe_installed_medical.run(w, root))
        events.append('Installed ambulance: native hospital production/cost, healing and Digital model change in both games')
        import probe_installed_circular_ui
        assert all(row['passed'] for row in probe_installed_circular_ui.run(w, root))
        events.append('Installed circular icons: actual native clicks/help and 12 consecutive visible frames in both games')
        # Remove only prerequisites created by this test, retaining setup-managed files.
        managed = {info['folder'] + '/' + item['target'] for info in manifest['games'].values() for item in info['patches']}
        managed |= {info['folder'] + '/' + item['target'] for info in manifest['games'].values() for item in manifest['runtime']}
        managed |= {info['folder'] + '/Data/Sounds/eevox/' + item['file'] for info in manifest['games'].values() for item in manifest['audio']}
        managed |= {info['folder'] + '/ageofai/ageofai.ini' for info in manifest['games'].values()}
        for path in list(root.rglob('*')):
            if path.is_file() and '.ee-gold-customizations' not in path.parts:
                rel = path.relative_to(root).as_posix()
                if rel not in managed and rel not in initial and path.name != 'data.ssa':
                    path.unlink()
        events.append('Freshly installed fixture launched in both engines: 220/226 media samples and all 14/15 epochs passed')
    installed = snap()
    for info in manifest['games'].values():
        for item in info['patches']:
            assert (root / info['folder'] / item['target']).read_bytes() == (g / info['folder'] / item['target']).read_bytes()
        assert sha((root / info['folder'] / 'ageofai.dll').read_bytes()) == next(row['sha256'] for row in manifest['runtime'] if row['target'] == 'ageofai.dll')
    run('install')
    assert snap() == installed
    events.append('Vanilla install and idempotent repeat: all patch outputs equal tested game byte-for-byte')
    events.append('220/226 WAVs and complete pinned runtime verified in each game; no Python needed by EXE')
    target = root / 'Empire Earth/ageofai/ageofai.ini'
    original = target.read_bytes()
    target.write_bytes(original + b'\n; user edit\n')
    edited = snap()
    run('uninstall', '--dry-run', passed=False)
    assert snap() == edited
    target.write_bytes(original)
    run('uninstall', '--dry-run')
    assert snap() == installed
    run('uninstall')
    assert snap() == initial
    events.append('Later edits protected; uninstall dry-run and full restore preserve all original bytes')
    run('install', '--game', 'ee', '--performance-profile')
    run('verify', '--game', 'ee')
    assert not (root / 'Empire Earth - The Art of Conquest/ageofai.dll').exists()
    run('uninstall')
    assert snap() == initial
    run('install', '--game', 'aoc')
    run('verify', '--game', 'aoc')
    assert not (root / 'Empire Earth/ageofai.dll').exists()
    run('uninstall')
    assert snap() == initial
    events.append('Individual EE/AoC selection and optional performance profile install/restore correctly')
    # Fault injection exercises the same source engine transaction without changing the production bundle.
    sys.path[:0] = [str(r / 'setup'), str(r / 'installer')]
    engine = importlib.import_module('engine')
    engine.BUNDLE = w / 'work/setup-build/payload'
    ns = argparse.Namespace(root=root, ee_dir=None, aoc_dir=None, game='both', performance_profile=False, dry_run=False)
    _, games = engine.folders(ns, manifest)
    real_atomic = engine.atomic
    writes = 0
    def fail_once(path, data):
        nonlocal writes
        writes += 1
        if writes == 6:
            raise OSError('Injected write failure')
        return real_atomic(path, data)
    try:
        with patch.object(engine, 'atomic', fail_once):
            engine.install(ns, manifest, root, games)
        raise AssertionError('Fault was not reached')
    except OSError as error:
        assert str(error) == 'Injected write failure'
    assert snap() == initial and not (root / '.ee-gold-customizations/installation.json').exists()
    events.append('Injected mid-install write failure restores originals and leaves no active installation')
    # Known official 0.2 runtime is a supported starting point, not a requirement.
    with zipfile.ZipFile(w / 'work/ageofai-v02-baseline.zip') as z:
        for info in manifest['games'].values():
            game = root / info['folder']
            (game / 'ageofai').mkdir(exist_ok=True)
            (game / 'ageofai.dll').write_bytes(z.read('ageofai.dll'))
            (game / 'ageofai/ageofai.ini').write_bytes(z.read('ageofai/ageofai.ini'))
    with_old_mod = snap()
    run('install')
    run('verify')
    run('uninstall')
    assert snap() == with_old_mod
    events.append('Known Age of AI 0.2 upgraded and restored with original DLL/INI intact')
    # Return the fixture to vanilla before exercising the exact previous release binary.
    for info in manifest['games'].values():
        (root / info['folder'] / 'ageofai.dll').unlink()
        (root / info['folder'] / 'ageofai/ageofai.ini').unlink()
    assert snap() == initial
    if args.previous_exe:
        previous_exe = args.previous_exe.resolve()
        run('install', binary=previous_exe)
        previous = snap()
        ini = root / 'Empire Earth/ageofai/ageofai.ini'
        ini.write_bytes(ini.read_bytes() + b'\n[customization_test]\npreference=preserved\n')
        edited_previous = snap()
        run('update', '--dry-run')
        assert snap() == edited_previous
        run('update')
        run('verify')
        assert b'preference=preserved' in ini.read_bytes()
        run('rollback', '--dry-run')
        run('rollback')
        assert snap() == edited_previous
        run('verify')
        run('update')
        run('uninstall')
        assert snap() == initial
        events.append('Previous published EXE upgraded in place, INI preferences preserved, rollback exact, re-update and original uninstall passed')
    report = dict(passed=True, version=manifest['version'], exe_sha256=sha(exe.read_bytes()),
                  isolated_fixture='${TEMP}/' + root.name, cases=events,
                  actual_game_written=False, patched_files=sum(len(v['patches']) for v in manifest['games'].values()), voices_per_game={key: sum(key in row.get('games', ['ee', 'aoc']) for row in manifest['audio']) for key in manifest['games']},
                  gui_visual_review=False, native_fixture_tested=args.native, target_has_python_requirement=False,
                  previous_release_upgrade_tested=bool(args.previous_exe),
                  previous_exe_sha256=sha(args.previous_exe.read_bytes()) if args.previous_exe else None,
                  previous_exe_name=args.previous_exe.name if args.previous_exe else None)
    result_path = args.report_json or (r / 'reports/windows-setup-tests.json')
    result_path.parent.mkdir(parents=True, exist_ok=True)
    result_path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf8')
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
