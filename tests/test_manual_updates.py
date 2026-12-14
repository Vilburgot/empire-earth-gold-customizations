"""Meaningful update/rollback/recovery regressions with real BSDIFF40 patches."""
from pathlib import Path
import argparse
import copy
import json
import sys
import tempfile
import unittest
from unittest.mock import patch
import bsdiff4

R = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(R / 'setup'), str(R / 'installer')]
import engine as e
import maintenance as m


class UpdateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='eegc-unit-')
        self.root = Path(self.temp.name) / 'game'
        self.game = self.root / 'Empire Earth'
        (self.game / 'ageofai').mkdir(parents=True)
        (self.game / 'game.exe').write_bytes(b'vanilla executable')
        (self.game / 'ageofai/legacy.txt').write_bytes(b'preexisting original file')
        (self.game / 'ageofai/ageofai.ini').write_bytes(b'[general]\nenabled=0\n[display]\nchoice=original\n')
        self.initial = self.snap()
        self.args = argparse.Namespace(root=self.root, ee_dir=None, aoc_dir=None, game='both',
                                       performance_profile=False, dry_run=False, force=False)
        self.games = {'ee': self.game}
        self.closed = patch.object(e, 'ensure_closed', lambda: None)
        self.closed.start()
        self.pack('2.0.0')

    def tearDown(self):
        self.closed.stop()
        self.temp.cleanup()

    def snap(self):
        return {p.relative_to(self.game).as_posix(): p.read_bytes() for p in self.game.rglob('*') if p.is_file()}

    def state(self):
        return m.read_state(self.root)

    def pack(self, v, retired=False):
        payload = Path(self.temp.name) / ('payload-' + v)
        payload.mkdir(exist_ok=True)
        def put(name, data):
            path = payload / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        original = b'vanilla executable'
        target = ('modified executable ' + v).encode()
        delta = bsdiff4.diff(original, target)
        put('patches/exe.bsdiff', delta)
        runtime = []
        for name, content in [('ageofai.dll', ('runtime-' + v).encode()),
                              ('ageofai/legacy.txt', b'legacy mod')]:
            if retired and name.endswith('legacy.txt'):
                continue
            put('runtime/' + name, content)
            runtime.append(dict(target=name, file='runtime/' + name, sha256=e.digest(content),
                                accepted_existing_sha256=[e.digest(b'preexisting original file')]))
        put('runtime/default-ageofai.ini', b'[general]\nenabled=1\n')
        audio = []
        for name in (['b.wav'] if retired else ['a.wav', 'b.wav'] if v != '2.0.0' else ['a.wav']):
            content = (name + ':' + v).encode()
            put('audio/generated/' + name, content)
            audio.append(dict(file=name, sha256=e.digest(content)))
        self.manifest = dict(version=v, required_ini=[['general', 'enabled', '1']], performance_ini=[],
                             supported_ageofai_sha256={e.digest(('runtime-' + v).encode()): v},
                             games={'ee': dict(folder='Empire Earth', exe='game.exe', patches=[
                                 dict(target='game.exe', source='file', source_sha256=e.digest(original),
                                      target_sha256=e.digest(target), target_size=len(target), patch='patches/exe.bsdiff',
                                      patch_sha256=e.digest(delta))])}, audio=audio, runtime=runtime)
        e.BUNDLE = payload
        return self.manifest

    def install(self):
        m.install(self.args, self.manifest, self.root, self.games)

    def test_multiple_updates_rollback_and_original_uninstall(self):
        self.install()
        first = self.snap()
        ini = self.game / m.INI
        ini.write_bytes(ini.read_bytes() + b'\n[preferences]\ncamera=personal\n')
        self.pack('2.1.0')
        self.install()
        self.assertIn(b'camera=personal', ini.read_bytes())
        second = self.snap()
        self.pack('2.2.0', retired=True)
        self.install()
        self.assertEqual((self.game / 'ageofai/legacy.txt').read_bytes(), b'preexisting original file')
        self.assertFalse((self.game / 'Data/Sounds/eevox/a.wav').exists())
        m.rollback(self.args, self.root)
        self.assertEqual(self.snap(), second)
        m.rollback(self.args, self.root)
        self.assertEqual(self.state()['version'], '2.0.0')
        self.assertIn(b'camera=personal', ini.read_bytes())
        self.assertEqual((self.game / 'game.exe').read_bytes(), first['game.exe'])
        # Old-state INI hash protects a preference that was edited before updating.
        ini.write_bytes(first[m.INI])
        m.uninstall(self.args, self.root)
        self.assertEqual(self.snap(), self.initial)

    def test_accepts_legacy_2_0_state(self):
        self.install()
        state = self.state()
        for key in ['state_format', 'manifest', 'managed_games', 'rollback_transaction']:
            state.pop(key, None)
        e.atomic(self.root / e.STATE_FOLDER / 'installation.json', m._state_bytes(state))
        self.pack('2.1.0')
        self.install()
        self.assertEqual(self.state()['state_format'], 2)
        m.uninstall(self.args, self.root)
        self.assertEqual(self.snap(), self.initial)

    def test_dry_run_downgrade_and_foreign_edits(self):
        self.install()
        before = self.snap()
        state = self.state()
        self.pack('2.1.0')
        self.args.dry_run = True
        self.install()
        self.assertEqual(self.snap(), before)
        self.assertEqual(self.state(), state)
        self.args.dry_run = False
        self.install()
        self.pack('2.0.0')
        with self.assertRaisesRegex(RuntimeError, 'mais antigo'):
            self.install()
        self.pack('2.2.0')
        target = self.game / 'game.exe'
        target.write_bytes(b'foreign changes')
        before = self.snap()
        with self.assertRaisesRegex(RuntimeError, 'alterado'):
            self.install()
        self.assertEqual(self.snap(), before)

    def test_damaged_original_backup_stops_before_writes(self):
        self.install()
        entry = next(x for x in self.state()['entries'] if x['relative'] == 'game.exe')
        Path(entry['backup']).write_bytes(b'bad backup')
        self.pack('2.1.0')
        before = self.snap()
        with self.assertRaisesRegex(RuntimeError, 'danificado'):
            self.install()
        self.assertEqual(self.snap(), before)

    def test_write_exception_restores_previous_files_and_state(self):
        self.install()
        before, state = self.snap(), self.state()
        self.pack('2.1.0')
        actual = e.atomic
        calls = 0
        def fail_once(path, data):
            nonlocal calls
            calls += 1
            if calls == 4:
                raise OSError('simulated write failure')
            actual(path, data)
        with patch.object(e, 'atomic', fail_once):
            with self.assertRaises(OSError):
                self.install()
        self.assertEqual(self.snap(), before)
        self.assertEqual(self.state(), state)
        self.assertFalse((self.root / e.STATE_FOLDER / 'pending.json').exists())

    def test_interrupted_update_requires_explicit_recovery(self):
        self.install()
        before, state = self.snap(), self.state()
        self.pack('2.1.0')
        actual = e.atomic
        calls = 0
        def interrupt(path, data):
            nonlocal calls
            calls += 1
            if calls == 4:
                raise KeyboardInterrupt('simulated termination')
            actual(path, data)
        with patch.object(e, 'atomic', interrupt):
            with self.assertRaises(KeyboardInterrupt):
                self.install()
        with self.assertRaisesRegex(RuntimeError, 'interrompida'):
            self.install()
        m.recover(self.args, self.root)
        self.assertEqual(self.snap(), before)
        self.assertEqual(self.state(), state)
        self.install()
        self.assertEqual(self.state()['version'], '2.1.0')

    def test_retired_file_edit_blocks_rollback(self):
        self.install()
        self.pack('2.1.0', retired=True)
        self.install()
        target = self.game / 'ageofai/legacy.txt'
        target.write_bytes(b'edited after retirement')
        before = self.snap()
        with self.assertRaisesRegex(RuntimeError, 'alterado'):
            m.rollback(self.args, self.root)
        self.assertEqual(self.snap(), before)

    def test_numeric_versions(self):
        self.assertGreater(m.version('2.10.0'), m.version('2.9.9'))


if __name__ == '__main__':
    unittest.main()
