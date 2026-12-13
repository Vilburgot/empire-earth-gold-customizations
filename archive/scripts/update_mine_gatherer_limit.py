from pathlib import Path
import hashlib
import json
import struct
import sys

sys.path.insert(0, str(Path('work/ageofai-source/scripts/re').resolve()))
import dat_read

GAME_ROOT = Path(r'C:\Games\GOG\Empire Earth Gold')
TARGET_LIMIT = 12


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def field_offsets(table_name: str):
    out = {}
    seen = {}
    pos = 0
    for name, size, kind in dat_read.layout(table_name):
        seen[name] = seen.get(name, 0) + 1
        key = name if seen[name] == 1 else f'{name} #{seen[name]}'
        out[key] = (pos, size, kind)
        pos += size
    return out, pos


def patch_dbworld(game_folder: str, dats_dir: str) -> dict:
    dat_read.DATS = str(Path(dats_dir).resolve())
    path = GAME_ROOT / game_folder / 'Data/db/dbworld.dat'
    before_bytes = path.read_bytes()
    before_rows = dat_read.read(path, 'dbworld')
    layout, row_size = field_offsets('dbworld')
    assert row_size == 28, row_size

    row_index = 22
    before_row = before_rows[row_index]
    assert before_row['ID'] == 22 and before_row['Sequence number'] == 23, before_row
    assert before_row['Int/Min int'] == 6, before_row
    assert before_rows[76]['Int/Min int'] == 1000, before_rows[76]

    offset = 4 + row_index * row_size + layout['Int/Min int'][0]
    assert offset == 636, offset
    assert struct.unpack_from('<i', before_bytes, offset)[0] == 6

    patched = bytearray(before_bytes)
    struct.pack_into('<i', patched, offset, TARGET_LIMIT)
    path.write_bytes(patched)

    after_bytes = path.read_bytes()
    after_rows = dat_read.read(path, 'dbworld')
    assert len(after_rows) == len(before_rows)
    assert after_rows[row_index]['Int/Min int'] == TARGET_LIMIT
    assert all(
        after_rows[row_index][k] == before_row[k]
        for k in before_row
        if k != 'Int/Min int'
    )
    assert all(
        after_rows[i] == before_rows[i]
        for i in range(len(before_rows))
        if i != row_index
    )
    assert after_rows[76]['Int/Min int'] == 1000

    return {
        'game': game_folder,
        'database': 'Data/db/dbworld.dat',
        'record_index': row_index,
        'record_id': 22,
        'sequence_number': 23,
        'engine_label': 'Mining Limit (string 29681)',
        'byte_offset': offset,
        'previous_value': 6,
        'new_value': TARGET_LIMIT,
        'bytes': len(after_bytes),
        'sha256_before': sha256_bytes(before_bytes),
        'sha256_after': sha256_bytes(after_bytes),
    }


def patch_aoc_civpowers() -> dict:
    game_folder = 'Empire Earth - The Art of Conquest'
    dat_read.DATS = str(Path('work/dats-aoc').resolve())
    path = GAME_ROOT / game_folder / 'Data/db/dbcivpowers.dat'
    before_bytes = path.read_bytes()
    before_rows = dat_read.read(path, 'dbcivpowers')
    layout, row_size = field_offsets('dbcivpowers')
    assert row_size == 152, row_size

    row_index = next(i for i, r in enumerate(before_rows) if r['ID'] == 47)
    assert row_index == 9, row_index
    before_row = before_rows[row_index]
    assert before_row['Name'] == 'Advanced Mining', before_row
    assert before_row['Set amount'] == 7, before_row
    assert any(r['ID'] == 36 and r['Name'] == 'Elite Units Department' for r in before_rows)

    offset = 4 + row_index * row_size + layout['Set amount'][0]
    assert offset == 1492, offset
    assert struct.unpack_from('<i', before_bytes, offset)[0] == 7

    patched = bytearray(before_bytes)
    struct.pack_into('<i', patched, offset, TARGET_LIMIT)
    path.write_bytes(patched)

    after_bytes = path.read_bytes()
    after_rows = dat_read.read(path, 'dbcivpowers')
    assert len(after_rows) == len(before_rows) == 24
    assert after_rows[row_index]['Set amount'] == TARGET_LIMIT
    assert all(
        after_rows[row_index][k] == before_row[k]
        for k in before_row
        if k != 'Set amount'
    )
    assert all(
        after_rows[i] == before_rows[i]
        for i in range(len(before_rows))
        if i != row_index
    )

    return {
        'game': game_folder,
        'database': 'Data/db/dbcivpowers.dat',
        'record_index': row_index,
        'record_id': 47,
        'record_name': 'Advanced Mining',
        'sequence_number': 11,
        'reason': 'EE-AOC.exe (0x6835F9) overwrites EEPlayer+0xAE4 with Set amount; keeping 7 would downgrade 12 to 7 when Advanced Mining is active',
        'byte_offset': offset,
        'previous_value': 7,
        'new_value': TARGET_LIMIT,
        'bytes': len(after_bytes),
        'sha256_before': sha256_bytes(before_bytes),
        'sha256_after': sha256_bytes(after_bytes),
    }


def main():
    changes = [
        patch_dbworld('Empire Earth', 'work/ageofai-source/local/games/ee/dats'),
        patch_dbworld('Empire Earth - The Art of Conquest', 'work/dats-aoc'),
        patch_aoc_civpowers(),
    ]
    report = {
        'feature': '12 gatherers per mine (Gold, Stone, Iron)',
        'target_limit': TARGET_LIMIT,
        'resources_covered': [
            {'resource_type': 4, 'name': 'Stone', 'mine_object_ids': [38, 135, 279, 280, 281, 394, 408]},
            {'resource_type': 5, 'name': 'Gold', 'mine_object_ids': [50, 517, 518, 519, 520, 521]},
            {'resource_type': 6, 'name': 'Iron', 'mine_object_ids': [224, 616, 617]},
        ],
        'changes': changes,
    }
    out_path = Path('outputs/Limite-12-aldeoes-por-mina.json')
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
