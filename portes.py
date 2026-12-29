import struct

cles = bytes.fromhex("75725da061409bf7a736c0a21362f165"
                     "5546a412c20721c1418daa8a1dace146")
consts = [0x99fe231ae31b2636, 0x16941661cdb069d3,
          0xa04431f77190740a, 0x46e1ac1d8aaaf020]
cible = b"".join(struct.pack("<Q", c) for c in consts)
print(bytes(a ^ b for a, b in zip(cible, cles)).rstrip(b"\0").decode())
