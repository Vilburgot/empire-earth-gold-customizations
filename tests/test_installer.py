"""Format/configuration regressions; no game required."""
from pathlib import Path
import bz2
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'installer'))
from delta import apply, number
from install import ini_edit, inside
from vendor.blast import explode

def integer(value):
    return (abs(value) | ((1 << 63) if value < 0 else 0)).to_bytes(8, 'little')

class InstallerTests(unittest.TestCase):
    def test_signed_number(self):
        for value in (-123456, -1, 0, 1, 123456):
            self.assertEqual(number(integer(value)), value)

    def test_negative_old_seek(self):
        control = b''.join(integer(n) for n in (2, 0, -2, 2, 1, 0))
        blocks = [bz2.compress(x) for x in (control, bytes(4), b'!')]
        patch = b'BSDIFF40' + integer(len(blocks[0])) + integer(len(blocks[1])) + integer(5) + b''.join(blocks)
        self.assertEqual(apply(b'AB', patch, 5), b'ABAB!')
        for damaged, size in ((patch, 6), (patch[:34], 5)):
            with self.assertRaises(ValueError):
                apply(b'AB', damaged, size)

    def test_configuration_insertion_and_idempotence(self):
        source = b'; comment\r\n[GENERAL]\r\nEnabled = 0\r\nother=7\r\n[display]\r\nfoo=3\r\n'
        options = {('general', 'enabled'): '1', ('general', 'new'): '9', ('extra', 'key'): '5'}
        result = ini_edit(source, options)
        self.assertIn(b'Enabled = 1', result)
        self.assertIn(b'other=7', result)
        self.assertIn(b'new=9\n[display]', result)
        self.assertEqual(ini_edit(result, options), result)

    def test_path_containment(self):
        for path in ('../escape', 'C:/outside', '/outside'):
            with self.assertRaises(ValueError):
                inside(Path.cwd(), path)

    def test_dcl_known_sample_and_limit(self):
        sample = bytes.fromhex('00048224258f807f')
        self.assertEqual(explode(sample), b'AIAIAIAIAIAIA')
        with self.assertRaises(ValueError):
            explode(sample, max_output=4)

if __name__ == '__main__':
    unittest.main()
