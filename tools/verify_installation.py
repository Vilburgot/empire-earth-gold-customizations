"""Compare an existing installation with the documented snapshot. Does not patch files."""
from pathlib import Path
import argparse
import hashlib
import json
import struct


def pe_info(data):
    assert data[:2] == b'MZ'
    offset = struct.unpack_from('<I', data, 0x3c)[0]
    assert data[offset:offset + 4] == b'PE\0\0'
    machine, count = struct.unpack_from('<HH', data, offset + 4)
    optional_size, characteristics = struct.unpack_from('<HH', data, offset + 20)
    start = offset + 24 + optional_size
    sections = [data[start + i * 40:start + i * 40 + 8].rstrip(b'\0').decode('ascii') for i in range(count)]
    return dict(x86=machine == 0x14c, large_address_aware=bool(characteristics & 0x20), sections=sections)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game-root', type=Path, required=True)
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    manifest = json.loads((repo / 'reports/installation-manifest.json').read_text(encoding='utf8'))
    errors = 0
    for item in manifest['files']:
        path = args.game_root / item['path']
        if not path.is_file():
            print('MISSING', item['path'])
            errors += 1
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        match = digest == item['sha256']
        print('MATCH' if match else 'DIFFERENT', item['path'])
        errors += not match
    signature = bytes.fromhex('4380fbfa76d583450804817d08380200007cc5')
    for folder, filename, sound_count in [('Empire Earth', 'Empire Earth.exe', 1185),
                                          ('Empire Earth - The Art of Conquest', 'EE-AOC.exe', 1307)]:
        sound_count = manifest.get('sound_records', {}).get(folder, sound_count)
        game = args.game_root / folder
        exe = game / filename
        if not exe.exists():
            continue
        data = exe.read_bytes()
        info = pe_info(data)
        assert info['x86'] and info['large_address_aware'], filename
        assert '.eevox' in info['sections'], filename
        assert data.count(signature) == 1, filename
        world = (game / 'Data/db/dbworld.dat').read_bytes()
        assert struct.unpack_from('<i', world, 636)[0] == 12
        assert struct.unpack_from('<i', world, 2148)[0] == 1000
        if filename == 'EE-AOC.exe':
            civpowers = (game / 'Data/db/dbcivpowers.dat').read_bytes()
            assert struct.unpack_from('<i', civpowers, 1492)[0] == 16
        sounds = (game / 'Data/db/dbsounds.dat').read_bytes()
        assert struct.unpack_from('<I', sounds)[0] == sound_count
        voices = json.loads((repo / 'audio/manifest.json').read_text(encoding='utf8'))
        voices += json.loads((repo / 'audio/citizens-expansion-manifest.json').read_text(encoding='utf8'))
        for extra in manifest.get('extra_audio_manifests', {}).get(folder, []):
            voices += json.loads((repo / extra).read_text(encoding='utf8'))
        for item in voices:
            path = game / 'Data/Sounds/eevox' / item['file']
            assert hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256'], path
        print('STRUCTURE PASS', folder, json.dumps(info))
    print('Snapshot mismatches:', errors)
    print('A different hash can indicate a later update; this tool never writes or reapplies patches.')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
