import base64

d = open("devise.txt").read().strip()
x = base64.b64decode(d)
x = base64.b85decode(x)
x = bytes.fromhex(x.decode())
x = base64.b32decode(x)[::-1]
print(base64.b64decode(x + b"=" * (-len(x) % 4)).decode())
