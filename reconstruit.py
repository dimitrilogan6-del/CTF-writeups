import base64, re, struct, zlib

parts = {}
for line in open('journal.log'):
    m = re.search(r'xfer=(\w+) seq=(\d+)/(\d+) data=(\S+)', line)
    if m:
        parts.setdefault(m[1], {})[int(m[2])] = m[4]

for xfer, p in parts.items():
    data = base64.b64decode(''.join(p[i] for i in sorted(p)))
    open(f'xfer_{xfer}.bin', 'wb').write(data)
    print(xfer, len(p), 'morceaux,', len(data), 'octets,', data[:8])

# contrôle d'intégrité du PNG
d = open('xfer_4843.bin', 'rb').read()
i = 8
while i + 12 <= len(d):
    n = struct.unpack('>I', d[i:i+4])[0]
    print(d[i+4:i+8], n, zlib.crc32(d[i+4:i+8+n]) == struct.unpack('>I', d[i+8+n:i+12+n])[0])
    i += 12 + n
