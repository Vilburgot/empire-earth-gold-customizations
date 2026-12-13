from pathlib import Path
import hashlib, json, struct, sys

sys.path.insert(0, str(Path('work/ageofai-source/scripts/re').resolve()))
import dat_read

ROOT = Path(r'C:\Games\GOG\Empire Earth Gold')
UNIT = 170  # Inf01 - Rock Thrower
RATES = {'Stone gather rate': 7500.0, 'Gold gather rate': 4500.0, 'Iron gather rate': 4500.0}
CARRY = 10.0


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fields(name):
    out, seen, pos = {}, {}, 0
    for k, n, t in dat_read.layout(name):
        seen[k] = seen.get(k, 0) + 1
        key = k if seen[k] == 1 else f'{k} #{seen[k]}'
        out[key] = (pos, n, t)
        pos += n
    return out, pos


changes = []
for game, dats in [('Empire Earth', 'work/ageofai-source/local/games/ee/dats'),
                   ('Empire Earth - The Art of Conquest', 'work/dats-aoc')]:
    dat_read.DATS = str(Path(dats).resolve())
    path = ROOT / game / 'Data/db/dbobjects.dat'
    before = path.read_bytes()
    rows = dat_read.read(path, 'dbobjects')
    idx = next(i for i, r in enumerate(rows) if r['ID'] == UNIT)
    old = rows[idx]
    assert old['Unit type'] == 5 and old['TAI Script'] == 'Land Patrolling', old['Unit type']
    f, size = fields('dbobjects')
    base = 4 + idx * size
    data = bytearray(before)
    struct.pack_into('<i', data, base + f['Unit type'][0], 6)
    off, n, _ = f['TAI Script']
    s = b'Citizen'
    data[base + off: base + off + n] = s + b'\0' * (n - len(s))
    for k, v in RATES.items():
        struct.pack_into('<f', data, base + f[k][0], v)
    struct.pack_into('<f', data, base + f['Carry capacity'][0], CARRY)
    path.write_bytes(data)
    new = dat_read.read(path, 'dbobjects')
    assert len(new) == len(rows)
    changed = {k for k in old if new[idx][k] != old[k]}
    expect = {'Unit type', 'TAI Script', 'Carry capacity', *RATES}
    assert changed == expect, changed
    assert all(new[i] == rows[i] for i in range(len(rows)) if i != idx)
    changes.append(dict(game=game, row=idx, changed={k: [old[k], new[idx][k]] for k in sorted(changed)},
                        sha256_before=sha(before), sha256_after=sha(data)))

Path('outputs/Rock-Thrower-minerador.json').write_text(json.dumps(changes, indent=2, ensure_ascii=False), encoding='utf-8')
print(json.dumps(changes, indent=2, ensure_ascii=False))
