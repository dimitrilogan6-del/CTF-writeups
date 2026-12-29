keys = bytes.fromhex("04e368c5cb339e30976b76e8c5c0f723fdd3b0c8e9af552587cd7e2fd0e2897d"
    "9e1108037aa49ab100e086a2819a82acfa29c085a59534b60d5c185fd79412aedf9aa5b8e8f47b21fe2af590580832b7")
perm = bytes.fromhex("060e0f0b0a02090800050301070d040c")
tg = [bytes.fromhex("befb484607403c47185647dbe44a6307"),
      bytes.fromhex("4c450f2ddb47eb642fc9706d374cc642")]

def gen():  # S-box AES
    p = q = 1
    s = [0] * 256
    while True:
        p = p ^ ((p << 1) & 0xff) ^ (0x1b if p & 0x80 else 0)
        q ^= q << 1
        q ^= q << 2
        q ^= q << 4
        q &= 0xff
        if q & 0x80:
            q ^= 0x09
        x = q ^ (q<<1 | q>>7)&0xff ^ (q<<2 | q>>6)&0xff ^ (q<<3 | q>>5)&0xff ^ (q<<4 | q>>4)&0xff
        s[p] = (x ^ 0x63) & 0xff
        if p == 1:
            break
    s[0] = 0x63
    return s

S = gen()
inv = [0] * 256
for i, v in enumerate(S):
    inv[v] = i

def gm(a, b):
    r = 0
    for _ in range(8):
        if b & 1:
            r ^= a
        a = ((a << 1) ^ 0x1b) & 0xff if a & 0x80 else a << 1
        b >>= 1
    return r

def mix(s, m):
    o = []
    for c in range(4):
        b = s[4*c:4*c+4]
        for i in range(4):
            o.append(gm(b[i],m[0]) ^ gm(b[(i+1)%4],m[1]) ^ gm(b[(i+2)%4],m[2]) ^ gm(b[(i+3)%4],m[3]))
    return o

out = b""
for t in tg:
    s = list(t)
    for k in range(4, 0, -1):
        s = [a ^ b for a, b in zip(s, keys[16*k:16*k+16])]
        s = mix(s, [14, 11, 13, 9])
        n = [0] * 16
        for i in range(16):
            n[perm[i]] = s[i]
        s = [inv[x] for x in n]
    out += bytes(a ^ b for a, b in zip(s, keys[:16]))
print(out)
