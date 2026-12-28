from pathlib import Path
import struct


def embed_icon(exe, folder):
    """Update the seven Windows icon entries in the supported launcher build."""
    pe = struct.unpack_from("<I", exe, 60)[0]
    count = struct.unpack_from("<H", exe, pe + 6)[0]
    sections = {bytes(exe[i:i+8]).rstrip(b"\0"): i
                for i in range(pe + 264, pe + 264 + count * 40, 40)}
    r, tail = sections[b".rsrc"], sections[b".intro"]
    rva, _, raw = struct.unpack_from("<III", exe, r + 12)
    base, length, start = struct.unpack_from("<III", exe, tail + 12)
    assert start + length == len(exe)
    group = raw + struct.unpack_from("<I", exe, raw + 0x220)[0] - rva
    assert exe[group:group+6] == struct.pack("<HHH", 0, 1, 7)
    directory = bytearray(exe[group:group+6])
    payload = bytearray()
    for i, size in enumerate((16, 24, 32, 48, 64, 128, 256)):
        pos = group + 6 + 14*i
        assert exe[pos] == size % 256
        png = (folder / f"icon-{size}.png").read_bytes()
        assert struct.unpack_from(">II", png, 16) == (size, size)
        entry = struct.pack("<BBBBHHI", size % 256, size % 256, 0, 0, 1, 32, len(png))
        directory.extend(entry + struct.pack("<I", 118 + len(payload)))
        payload.extend(png)
        exe[pos:pos+12] = entry
        struct.pack_into("<II", exe, raw + 0x1b0 + 16*i, base + len(exe) - start, len(png))
        exe.extend(png)
        exe.extend(bytes(-len(exe) % 4))
    (folder / "VentanIa.ico").write_bytes(directory + payload)
    exe.extend(bytes(-len(exe) % 512))
    total = len(exe) - start
    struct.pack_into("<I", exe, tail + 8, total)
    struct.pack_into("<I", exe, tail + 16, total)
    struct.pack_into("<I", exe, pe + 80, (base + total + 4095) & ~4095)
    data = struct.unpack_from("<I", exe, pe + 32)[0]
    struct.pack_into("<I", exe, pe + 32, data + total - length)
