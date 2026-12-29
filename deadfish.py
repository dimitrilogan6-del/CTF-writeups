prog = open("cahier.txt").read()
a = 0
out = ""
for c in prog:
    if c == "i": a += 1
    elif c == "d": a -= 1
    elif c == "s": a *= a
    elif c == "o": out += chr(a)
    if a in (-1, 256): a = 0
print(out)
