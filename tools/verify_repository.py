"""Validate the published documentation and complete generated audio. Read-only."""
from pathlib import Path
import hashlib
import json
import re
import wave
import zipfile


def main():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / 'audio/manifest.json').read_text(encoding='utf8'))
    assert len(manifest) == 140
    expansion = json.loads((root / 'audio/citizens-expansion-manifest.json').read_text(encoding='utf8'))
    assert len(expansion) == 80
    hashes = set()
    for row in manifest + expansion:
        path = root / 'audio/generated' / row['file']
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        assert digest == row['sha256'], path
        assert len(data) == row['bytes'], path
        hashes.add(digest)
        with wave.open(str(path)) as sound:
            assert (sound.getnchannels(), sound.getsampwidth(), sound.getframerate()) == (1, 1, 22050), path
            assert sound.getnframes() == row['frames'], path
    assert len(hashes) == 220
    robot_manifest = root / 'audio/robot-citizens-manifest.json'
    robot_rows = json.loads(robot_manifest.read_text(encoding='utf8')) if robot_manifest.exists() else []
    if robot_rows:
        assert len(robot_rows) == 6
        for row in robot_rows:
            path = root / 'audio/generated' / row['file']
            assert hashlib.sha256(path.read_bytes()).hexdigest() == row['sha256'], path
            with wave.open(str(path)) as sound:
                assert (sound.getnchannels(), sound.getsampwidth(), sound.getframerate()) == (1, 1, 22050)
                assert abs(sound.getnframes() / 22050 - row['duration']) < .0001
        checks_robot = json.loads((root / 'reports/local-medical-update/robot-audio-verification.json').read_text())
        assert len(checks_robot) == 6 and all(r['format_pass'] and r['transcript_pass'] for r in checks_robot)
        native_robot = json.loads((root / 'reports/local-medical-update/robot-native-aoc.json').read_text())
        assert native_robot['passed'] and native_robot['sound_records'] == 1313
        assert native_robot['complete_generated_voice_set_loaded'] == 226
    assert len(list((root / 'audio/generated').glob('*.wav'))) == 220 + len(robot_rows)
    checks_new = json.loads((root / 'reports/citizen-voices-verification-final.json').read_text(encoding='utf8'))
    assert len(checks_new) == 80 and all(r['technical_pass'] for r in checks_new)
    assert sum(r['language'] == 'en' and r['english_transcript_pass'] for r in checks_new) == 64
    assert {r['file']: r['sha256'] for r in checks_new} == {r['file']: r['sha256'] for r in expansion}
    for game in ['ee', 'aoc']:
        native = json.loads((root / f'reports/citizen-voices-native-{game}.json').read_text())
        assert native['passed'] and native['all_epochs_covered']
        assert native['complete_generated_voice_set_loaded'] == 220
    deltas = json.loads((root / 'reports/citizen-voices-deltas.json').read_text())
    assert len(deltas['patches']) == 8 and deltas['reconstruction_passed']
    for row in deltas['patches']:
        data = (root / row['patch']).read_bytes()
        assert data.startswith(b'BSDIFF40') and hashlib.sha256(data).hexdigest() == row['patch_sha256']
    receipt_new = json.loads((root / 'reports/citizen-voices-package.json').read_text())
    zip_new = root / 'packages' / receipt_new['file']
    assert hashlib.sha256(zip_new.read_bytes()).hexdigest() == receipt_new['sha256']
    with zipfile.ZipFile(zip_new) as package_new:
        assert package_new.testzip() is None
        assert sum(p.endswith('.wav') for p in package_new.namelist()) == 80
        for row in expansion:
            assert hashlib.sha256(package_new.read('Data/Sounds/eevox/' + row['file'])).hexdigest() == row['sha256']
    new_horizons = json.loads((root / 'reports/new-horizons-7e6164b/completion.json').read_text())
    assert new_horizons['passed'] and new_horizons['installed_snapshot_mismatches'] == 0
    assert new_horizons['project_name'] == 'Empire Earth: New Horizons'
    assert not new_horizons['animals_added'] and not new_horizons['release_published']
    source_root = root / 'archive/source/new-horizons-7e6164b'
    source_manifest = json.loads((source_root / 'manifest.json').read_text())
    assert source_manifest['upstream_commit'] == new_horizons['upstream_commit']
    assert source_manifest['patch_applies_to_clean_upstream'] and len(source_manifest['files']) == 13
    assert hashlib.sha256((source_root / 'new-horizons.patch').read_bytes()).hexdigest() == source_manifest['patch_sha256']
    for row in source_manifest['files']:
        assert hashlib.sha256((source_root / row['path']).read_bytes()).hexdigest() == row['sha256']
    medical_source = root / 'archive/source/new-horizons-medical-7e6164b'
    medical_manifest = json.loads((medical_source / 'manifest.json').read_text())
    assert medical_manifest['patch_applied_to_clean_upstream'] and len(medical_manifest['files']) == 14
    for row in medical_manifest['files']:
        assert hashlib.sha256((medical_source / row['path']).read_bytes()).hexdigest() == row['sha256']
    nh_00166b37 = root / 'reports/new-horizons-00166b37/completion.json'
    if nh_00166b37.exists():
        nh_comp = json.loads(nh_00166b37.read_text(encoding='utf8'))
        assert nh_comp['passed'] and nh_comp['installed_snapshot_mismatches'] == 0
        src_00166b37 = root / 'archive/source/new-horizons-00166b37'
        man_00166b37 = json.loads((src_00166b37 / 'manifest.json').read_text(encoding='utf8'))
        assert man_00166b37['upstream_commit'] == nh_comp['upstream_commit'] == '00166b3715e0dd40fb9b91caa3e5bdd9b4685e69'
        assert man_00166b37['patch_applies_to_clean_upstream'] and len(man_00166b37['files']) == 14
        assert hashlib.sha256((src_00166b37 / 'new-horizons.patch').read_bytes()).hexdigest() == man_00166b37['patch_sha256']
        for row in man_00166b37['files']:
            assert hashlib.sha256((src_00166b37 / row['path']).read_bytes()).hexdigest() == row['sha256']
    models = json.loads((root / 'assets/ambulance/models.json').read_text())
    assert len(models) == 2
    for row in models:
        assert hashlib.sha256((root / 'assets/ambulance' / row['file']).read_bytes()).hexdigest() == row['sha256']
    for game in ['ee', 'aoc']:
        policy = json.loads((root / f'reports/new-horizons-7e6164b/policy-{game}.json').read_text())
        mining = json.loads((root / f'reports/new-horizons-7e6164b/mining-{game}.json').read_text())
        assert policy['passed'] and policy['dll_sha256'] == new_horizons['dll_sha256']
        assert mining['exit_code'] == 0 and mining['dll_sha256'] == new_horizons['dll_sha256']
        assert mining['quota']['12']['max_workers'] == 12
        if game == 'aoc':
            assert mining['quota']['16']['max_workers'] == 16
    migration = json.loads((root / 'reports/new-horizons-7e6164b/old-saves.json').read_text())
    assert len(migration) == 2 and all(r['passed'] and r['previous_save_unchanged'] for r in migration)
    setup_manifest = json.loads((root / 'setup/manifest.json').read_text(encoding='utf8'))
    setup_build = json.loads((root / 'reports/windows-setup-build.json').read_text())
    setup_tests = json.loads((root / 'reports/windows-setup-tests.json').read_text())
    assert setup_manifest['version'] == setup_build['version'] == setup_tests['version'] == '2.6.0'
    assert setup_manifest['upstream_commit'] == nh_comp['upstream_commit']
    assert setup_manifest['update_policy'] == 'manual-github-download'
    assert setup_tests['previous_release_upgrade_tested']
    assert len(setup_manifest['audio']) == 226
    assert sum(len(game['patches']) for game in setup_manifest['games'].values()) == 29
    assert setup_tests['passed'] and setup_tests['native_fixture_tested']
    assert setup_tests['exe_sha256'] == setup_build['sha256']
    updates = json.loads((root / 'reports/manual-update-regressions.json').read_text())
    recovery = json.loads((root / 'reports/windows-setup-recovery-tests.json').read_text())
    assert updates['passed'] and updates['tests_run'] >= 8 and not updates['network_calls']
    assert recovery['passed'] and recovery['explicit_recovery_tested']
    assert recovery['exe_sha256'] == setup_build['sha256']
    introduction = (root / 'README.md').read_text(encoding='utf8')
    assert all(phrase not in introduction.lower() for phrase in ['o usuário pediu', 'o usuário solicitou', 'por autorização do usuário'])
    assert introduction.rsplit('\n## ', 1)[1].startswith('License')
    assert (root / 'LICENSE').is_file() and (root / 'CONTRIBUTING.md').is_file()
    initiative = json.loads((root / 'reports/initiative-installation.json').read_text())
    direct = json.loads((root / 'reports/windows-setup-skip-2.0-to-2.2-tests.json').read_text())
    build = json.loads((root / 'reports/windows-setup-build.json').read_text())
    assert direct['passed'] and direct['previous_version'] == '2.0.0'
    historical_build = json.loads((root / 'reports/windows-setup-2.2.0-build.json').read_text())
    assert direct['version'] == historical_build['version'] and direct['exe_sha256'] == historical_build['sha256']
    assert direct['previous_release_upgrade_tested'] and not direct['intermediate_installer_used']
    icons = json.loads((root / 'assets/ui/citizen-initiative/manifest.json').read_text())
    runtime_icons = {row['target']: row for row in setup_manifest['runtime'] if row['target'].startswith('Data/Textures/eegc/')}
    assert len(icons) == len(runtime_icons) == 27
    for icon in icons:
        assert hashlib.sha256((root / 'assets/ui/citizen-initiative' / icon['file']).read_bytes()).hexdigest() == icon['sha256']
        assert runtime_icons['Data/Textures/eegc/' + icon['file']]['sha256'] == icon['sha256']
    for previous in ['2.0.0', '2.1.0', '2.2.0', '2.3.0', '2.4.0', '2.5.0']:
        path_test = json.loads((root / f'reports/windows-setup-upgrade-{previous}-to-2.6.0.json').read_text())
        assert path_test['passed'] and path_test['previous_release_upgrade_tested']
        assert path_test['exe_sha256'] == build['sha256'] and path_test['version'] == build['version']
        prefix = 'EmpireEarthNewHorizons' if previous in ['2.4.0', '2.5.0'] else 'EmpireEarthGoldCustomizations'
        assert path_test['previous_exe_name'] == f'{prefix}-Setup-{previous}.exe'
    for game in ['ee', 'aoc']:
        installed_ui = json.loads((root / f'reports/windows-setup-circular-ui-{game}.json').read_text())
        assert installed_ui['passed'] and installed_ui['installed_by_frozen_exe']
        assert not installed_ui['mod_files_copied_after_install'] and installed_ui['consecutive_frames'] == 12
        assert installed_ui['dll_sha256'] == next(row['sha256'] for row in setup_manifest['runtime'] if row['target'] == 'ageofai.dll')
    for game in ['ee', 'aoc']:
        control = json.loads((root / f'reports/initiative-native-{game}.json').read_text())
        assert control['passed'] and len(control['checks']) >= 11
        assert control['dll_sha256'] == initiative['dll_sha256']
        assert {r['range'] for r in control['range_cycle']} == {10, 15, 20, 30, 40}
        assert all(r['radius'] == r['map'] * r['range'] // 100 for r in control['range_cycle'])
    for game in ['ee', 'aoc']:
        report = json.loads((root / f'reports/windows-setup-native-{game}.json').read_text())
        assert report['passed'] and report['all_epochs_covered'] and report['complete_generated_voice_set_loaded'] == (220 if game == 'ee' else 226)
        medical = json.loads((root / f'reports/windows-setup-medical-{game}.json').read_text())
        assert medical['passed'] and medical['installed_by_frozen_exe'] and not medical['mod_files_copied_after_install']
        assert medical['native_hospital_production'] and medical['exact_cost'] and medical['healing'] and medical['digital_model_change']

    catalog = json.loads((root / 'catalogs/Elite-Units-Department.json').read_text(encoding='utf8'))
    assert len(catalog['units']) == 100
    assert catalog['bonus'] == 36 and catalog['building'] == 753
    checks = json.loads((root / 'reports/Verificacao-falas.json').read_text(encoding='utf8'))
    assert len(checks) == 140 and all(row['passed'] for row in checks)
    for document in root.rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', document.read_text(encoding='utf8')):
            if target.startswith(('https://', 'http://', '#', 'mailto:')):
                continue
            target = target.split('#', 1)[0].strip('<>')
            assert (document.parent / target).exists(), (document.relative_to(root), target)

    archive = root / 'packages/empire-earth-additional-voices.zip'
    with zipfile.ZipFile(archive) as package:
        names = package.namelist()
        assert sum(name.endswith('.wav') for name in names) == 140
        assert package.testzip() is None
        for row in manifest:
            data = package.read('Data/Sounds/eevox/' + row['file'])
            assert hashlib.sha256(data).hexdigest() == row['sha256']
    addon = json.loads((root / 'installer/manifest.json').read_text(encoding='utf8'))
    patches = [p for game in addon['games'].values() for p in game['patches']]
    assert len(patches) == 24
    for item in patches:
        data = (root / item['patch']).read_bytes()
        assert data.startswith(b'BSDIFF40')
        assert hashlib.sha256(data).hexdigest() == item['patch_sha256']
    receipt = json.loads((root / 'reports/addon-package.json').read_text(encoding='utf8'))
    package = root / 'packages' / receipt['file']
    assert hashlib.sha256(package.read_bytes()).hexdigest() == receipt['sha256']
    with zipfile.ZipFile(package) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == receipt['files']
        assert sum(p.endswith('.bsdiff') for p in archive.namelist()) == 24
        for path in archive.namelist():
            # The frozen 1.1 package keeps its original guide; the working guide also documents later local development.
            # Its original contents remain covered by the whole-package SHA-256 checked above.
            if path == 'INSTALL.md':
                continue
            frozen = archive.read(path)
            current = (root / path).read_bytes()
            if path == 'installer/THIRD_PARTY.md':
                # The historical notice text is unchanged; only current language navigation was added.
                navigation = '\n\n[English](THIRD_PARTY.en.md) | **Português (Brasil)**'.encode('utf8')
                current = current.replace(b'\r\n', b'\n').replace(navigation, b'', 1)
            if Path(path).suffix.lower() in {'.json', '.py', '.ps1', '.md', '.txt'}:
                # Git normalizes these working files to LF; the frozen ZIP keeps its original bytes.
                assert frozen.replace(b'\r\n', b'\n') == current.replace(b'\r\n', b'\n'), path
            else:
                assert frozen == current, path
    print(f'PASS: published baseline, {220 + len(robot_rows)} stored WAVs, formats, hashes, catalogue, transcriptions, native epoch tests, links, patches and frozen ZIPs.')


if __name__ == '__main__':
    main()
