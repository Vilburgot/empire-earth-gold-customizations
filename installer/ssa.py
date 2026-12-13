"""Read selected resources from a local Empire Earth SSA without modifying it."""
from pathlib import Path
import struct
from vendor.blast import explode


def resource(path, name):
    path = Path(path)
    if not path.is_file():
        return None
    wanted = name.lower().replace('/', '\\')
    with path.open('rb') as stream:
        header = stream.read(16)
        if len(header) != 16:
            raise ValueError('Invalid SSA header')
        length = struct.unpack_from('<I', header, 12)[0]
        if length > 16 * 1024 * 1024:
            raise ValueError('SSA index too large')
        index = stream.read(length)
        position = 0
        total = path.stat().st_size
        while position + 4 <= len(index):
            size = struct.unpack_from('<I', index, position)[0]
            position += 4
            if size == 0:
                break
            if size > 1024 or position + size + 12 > len(index):
                raise ValueError('Invalid SSA index entry')
            entry = index[position:position + size].rstrip(b'\0').decode('latin1').lower()
            position += size
            first, last, _ = struct.unpack_from('<III', index, position)
            position += 12
            if entry != wanted:
                continue
            if first > last or last >= total:
                raise ValueError('Invalid SSA resource range')
            stream.seek(first)
            data = stream.read(last - first + 1)
            if data[:4] == b'PK01':
                expected = struct.unpack_from('<I', data, 4)[0]
                if expected > 32 * 1024 * 1024:
                    raise ValueError('SSA resource too large')
                data = explode(data[12:])
                if len(data) != expected:
                    raise ValueError('SSA decompression size mismatch')
            return data
    return None
