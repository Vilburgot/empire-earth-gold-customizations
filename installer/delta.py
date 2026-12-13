"""Read BSDIFF40 patches using only Python's standard library.

The generator uses bsdiff4, but installing the add-on does not require it.
"""
import bz2


def number(data):
    if len(data) != 8:
        raise ValueError('Truncated BSDIFF number')
    value = int.from_bytes(data, 'little') & ((1 << 63) - 1)
    return -value if data[7] & 128 else value


def apply(old, patch, expected_size):
    if patch[:8] != b'BSDIFF40' or len(patch) < 32:
        raise ValueError('Unsupported delta format')
    control_size, diff_size, size = [number(patch[i:i + 8]) for i in (8, 16, 24)]
    if min(control_size, diff_size, size) < 0 or size != expected_size or size > 64 * 1024 * 1024:
        raise ValueError('Invalid delta size')
    if 32 + control_size + diff_size > len(patch):
        raise ValueError('Truncated delta')
    control = bz2.decompress(patch[32:32 + control_size])
    diff = bz2.decompress(patch[32 + control_size:32 + control_size + diff_size])
    extra = bz2.decompress(patch[32 + control_size + diff_size:])
    output = bytearray(size)
    oldpos = newpos = cp = dp = ep = 0
    while newpos < size:
        if cp + 24 > len(control):
            raise ValueError('Missing delta control')
        x, y, z = [number(control[cp + i:cp + i + 8]) for i in (0, 8, 16)]
        cp += 24
        if x < 0 or y < 0 or newpos + x + y > size:
            raise ValueError('Invalid delta control')
        if dp + x > len(diff) or ep + y > len(extra):
            raise ValueError('Missing delta data')
        for i in range(x):
            source = old[oldpos + i] if 0 <= oldpos + i < len(old) else 0
            output[newpos + i] = (diff[dp + i] + source) & 255
        newpos += x
        oldpos += x
        dp += x
        output[newpos:newpos + y] = extra[ep:ep + y]
        newpos += y
        ep += y
        oldpos += z
    return bytes(output)
