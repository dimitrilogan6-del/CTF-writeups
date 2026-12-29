# Cryptographie

## Tambour parleur de Kongodjan (César)
Le début du texte ressemble à « Ici le tambour de Kongodjan » : X devient I, décalage de 15 (on avance de 11 pour déchiffrer).
```python
def dec(s, k=11):
    return ''.join(chr((ord(c)-97+k)%26+97) if c.islower() else
                   chr((ord(c)-65+k)%26+65) if c.isupper() else c for c in s)
```

## Poids à peser l'or (multi-encodages)
Huit messages, un seul vrai.

| Poids | Technique | Résultat |
|---|---|---|
| tortue | Base64 | leurre |
| lion | hexadécimal | leurre |
| caméléon | ROT13 | faux flag |
| hibou | Base64 inversé | indice : l'araignée garde le vrai poids |
| crocodile | Vigenère (clé `crocodile`) | leurre |
| éléphant | XOR un octet (`t`) | faux flag |
| araignée | AES-128-ECB, clé = MD5(`araignee`) | **vrai flag** |
| serpent | rail fence, 3 rails | leurre |

```bash
k=$(printf araignee | md5sum | cut -d' ' -f1)
# remplacer la valeur ci-dessous par les 32 octets hexadécimaux complets du défi
echo "<HEX_DU_DEFI>" | xxd -r -p | openssl enc -d -aes-128-ecb -K $k
```

## KpakpatoPay (Diffie-Hellman maison)
`seed(3063)` rend les tirages reproductibles et `P = 199` est trop petit. La clé rejouée vaut 130.
`c` est la liste des 29 entiers du reçu.
```python
from random import randint, seed
seed(3063); P,G=199,150
a=randint(P//2,P-2); b=randint(3,G-1)
cle=pow(pow(G,b,P),a,P)
m=[((v//37)^(cle&0xFF))//cle-22 for v in c]
t=''.join(chr(((m[i]-i)%256)^ord('abidjan'[i%7])) for i in range(len(m)))
print(t[8:]+t[:8])
```

## Étude du notaire (ECDSA, nonces LCG)
secp256k1, six signatures, `k(i+1) = ALPHA*k(i) + BETA mod n`.
1. Chaque nonce est affine en `d` : `k_i = h_i/s_i + (r_i/s_i)*d`.
2. Les différences `d_i = k(i+1) - k_i` forment une suite géométrique, donc `d(i+1)^2 = d_i * d(i+2)`.
3. On obtient 3 polynômes de degré 2 en `d` ; leur PGCD donne la clé privée.
4. Registre déchiffré en AES-256-CBC avec `SHA-256(d)`.

## Sage de Korhogo (ECDSA, nonces biaisés)
Dix signatures ; les nonces font 192 bits au lieu de 256.
1. `k_i = U_i + T_i*d mod n`, avec `T_i = r_i/s_i`, `U_i = z_i/s_i`, `k_i < 2^192`.
2. Problème du nombre caché : réseau de dimension m+2, `B = 2^192`, `W = 2^64`, centrage par `B/2`.
3. LLL puis BKZ (`fpylll`) ; l'avant-dernière coordonnée d'un vecteur court donne `d` au signe près.
4. Validation : déchiffrement AES-256-CBC, clé `SHA-256(d)`, remplissage PKCS#7 valide.

## À retenir
Pas de cryptographie maison, pas de graine fixe. Un nonce ECDSA doit être uniforme, unique et imprévisible (ou RFC 6979).
