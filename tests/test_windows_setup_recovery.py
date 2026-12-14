"""Exercise explicit recovery with the frozen EXE after a simulated abrupt interruption."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from unittest.mock import patch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', type=Path, required=True)
    parser.add_argument('--exe', type=Path, required=True)
    args = parser.parse_args()
    r = Path(__file__).resolve().parents[1]
    w = args.workspace.resolve()
    report = json.loads((r / 'reports/windows-setup-tests.json').read_text())
    root = (Path(tempfile.gettempdir()) / Path(report['isolated_fixture']).name).resolve()
    root.relative_to(Path(tempfile.gettempdir()).resolve())
    assert root.name.startswith('eegc-setup-') and root.is_dir()
    assert not (root / '.ee-gold-customizations/installation.json').exists()
    sys.path[:0] = [str(r / 'setup'), str(r / 'installer')]
    import engine as e
    e.BUNDLE = w / 'work/setup-build/payload'
    manifest = json.loads((e.BUNDLE / 'manifest.json').read_text())
    ns = argparse.Namespace(root=root, ee_dir=None, aoc_dir=None, game='both', performance_profile=False, dry_run=False)
    _, games = e.folders(ns, manifest)
    def snap():
        return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob('*')
                if p.is_file() and e.STATE_FOLDER not in p.parts and p.suffix != '.ssa'}
    original = snap()
    actual = e.atomic
    calls = 0
    def interrupt(path, data):
        nonlocal calls
        calls += 1
        if calls == 4:
            raise KeyboardInterrupt('simulated abrupt termination')
        return actual(path, data)
    with patch.object(e, 'atomic', interrupt):
        try:
            e.install(ns, manifest, root, games)
            raise AssertionError('Interruption was not reached')
        except KeyboardInterrupt:
            pass
    assert (root / e.STATE_FOLDER / 'pending.json').is_file()
    partial = snap()
    assert partial != original
    results = []
    for action, dry_run, expected in [('install', True, False), ('recover', True, True), ('recover', False, True)]:
        output = w / 'work' / ('recovery-' + action + '-' + str(dry_run) + '.json')
        command = [str(args.exe.resolve()), '--action', action, '--root', str(root), '--report-json', str(output)]
        if dry_run:
            command.append('--dry-run')
        env = dict(os.environ, PATH=str(Path(os.environ.get('SystemRoot', r'C:\Windows')) / 'System32'))
        proc = subprocess.run(command, timeout=120, env=env)
        result = json.loads(output.read_text(encoding='utf8'))
        assert result['passed'] == expected and proc.returncode == (0 if expected else 1), result
        if dry_run:
            assert snap() == partial
        results.append(dict(action=action, dry_run=dry_run, passed=result['passed']))
    assert snap() == original
    assert not (root / e.STATE_FOLDER / 'pending.json').exists()
    assert not (root / e.STATE_FOLDER / 'installation.json').exists()
    final = dict(passed=True, version=manifest['version'], exe_sha256=hashlib.sha256(args.exe.read_bytes()).hexdigest(),
                 original_files_restored=True, pending_operation_blocks_install=True, explicit_recovery_tested=True,
                 actions=results, actual_game_written=False)
    (r / 'reports/windows-setup-recovery-tests.json').write_text(json.dumps(final, indent=2) + '\n', encoding='utf8')
    print(json.dumps(final))


if __name__ == '__main__':
    main()
