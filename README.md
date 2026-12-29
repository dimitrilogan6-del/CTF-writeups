# Stéganographie

## proverbes.txt (SNOW)
`cat -A` montre des tabulations et espaces en fin de ligne.
```bash
stegsnow proverbes.txt     # correct
stegsnow -C proverbes.txt  # faux ici : le message n'est pas compressé
```

## phare.png (bloc PNG personnalisé)
Leurres : commentaire base64, faux flag après `IEND`, LSB rouge, ZIP caché (bloc `arCh`).
Le vrai message est dans le bloc `phAr`, chiffré en XOR avec `bassam`. Script : [phare.py](phare.py)

## Lagune Noire (stegsnow, trafic, OpenSSL)
1. `stegsnow manifeste.txt` (sans mot de passe) révèle un indice et un message `U2FsdGVkX1...` (`Salted__`).
2. Le mot de passe est le jeton `debug` visible dans le trafic (requête qui obtient un 200) :
```bash
tshark -r trafic.pcap -Y 'http.request.uri contains "debug"' -T fields -e frame.number -e ip.src -e http.request.uri
```
3. Déchiffrement :
```bash
echo '<MESSAGE_BASE64>' | openssl enc -d -aes-256-cbc -pbkdf2 -a -A -pass pass:<JETON_DEBUG>
```
