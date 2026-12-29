import struct, zlib

d = bytearray(open('pancarte.png', 'rb').read())
d[0:4] = b'\x89PNG'
d[12:16] = b'IHDR'
open('pancarte_ok.png', 'wb').write(d)

i = 8
while i + 12 <= len(d):
    n = struct.unpack('>I', d[i:i+4])[0]
    t = bytes(d[i+4:i+8])
    crc = struct.unpack('>I', d[i+8+n:i+12+n])[0]
    print(t, n, 'OK' if zlib.crc32(d[i+4:i+8+n]) == crc else 'CRC FAUX')
    i += 12 + n
