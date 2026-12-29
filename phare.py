d = open('phare.png', 'rb').read()
i = d.find(b'phAr') + 4
print(bytes(c ^ b'bassam'[k % 6] for k, c in enumerate(d[i:i+30])).decode())
