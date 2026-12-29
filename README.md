# Encodage et langages ésotériques

## Invitation de mariage
Un entier de 77 chiffres : c'est un texte converti en nombre (big-endian).
```python
n = 30453860950076901763361979452319441496571342247218933568150730148207422486909
print(n.to_bytes((n.bit_length()+7)//8, 'big').decode())
```

## devise.txt (encodages en chaîne)
Base64, Base85, hexadécimal, Base32, inversion, puis Base64. Script : [devise.py](devise.py)

## cahier.txt (Deadfish)
Commandes `i` (+1), `d` (-1), `s` (carré), `o` (afficher). L'accumulateur revient à 0 s'il vaut -1 ou 256. Script : [deadfish.py](deadfish.py)

## À retenir
Identifier l'alphabet à chaque couche. Encoder n'est pas chiffrer.
