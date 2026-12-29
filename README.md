# Forensics et réseau

## depot.bundle (historique Git)
Un secret supprimé reste dans les anciens commits.
```bash
git clone depot.bundle depot && cd depot
git branch -a
git log --all --oneline -- .ci/
git log --all -p -S'JETON_ADMIN'
echo '<BASE64_DU_JETON>' | base64 -d
```
> Résolu à partir d'un dump hexadécimal : commandes à relancer sur le fichier d'origine pour confirmer.

## Fil d'Ariane (EXIF)
Relier photo, annonces et notes par le numéro de série (Fujifilm X-T30, `6B417416`).
```bash
exiftool photos/*.png | grep -E 'File Name|Camera Model|Serial'
grep -l 6B417416 annonces/*.html
grep -A2 kb_photo notes/*.html
```
Leurre : l'annonce 101 propose aussi un X-T30, avec un autre numéro. Les EXIF sont modifiables et ne prouvent pas seuls une culpabilité.

## cage.zip (commentaire ZIP)
Le code est dans le commentaire global de l'archive ; `perroquet.py` est un leurre.
```bash
unzip -z cage.zip
echo '<HEX_DU_COMMENTAIRE>' | xxd -r -p
```

## pancarte.png (en-tête PNG abîmé)
Signature effacée (octets 0 à 3) et `ihdr` en minuscules. Script : [repare_png.py](repare_png.py)

## compte-rendu.pdf (métadonnées)
`exiftool compte-rendu.pdf`, puis décoder en base64 les champs `Keywords` (indice) et `Author` (flag).

## reseau.pcap (ARP spoofing)
Vraie passerelle : `192.0.2.1` (`00:1e:58:c6:68:21`).
```bash
tshark -r reseau.pcap -Y 'arp.opcode==2 && arp.src.proto_ipv4==192.0.2.1 && arp.src.hw_mac!=00:1e:58:c6:68:21' \
  -T fields -e frame.number -e arp.src.hw_mac -e arp.dst.hw_mac | head
tshark -r reseau.pcap -Y 'arp.opcode==1' -T fields -e arp.src.hw_mac -e arp.src.proto_ipv4
```
Usurpateur `b8:27:eb:ce:e4:7e`, premier poste trompé `192.0.2.21` (trame 142). La trame 69 est une fausse piste.

## journal.log (exfiltration dans les logs)
Lignes `xfer=ID seq=N/TOTAL data=BASE64`. Le transfert 4843 est un PNG, `aeac` un leurre. Le PNG affiche une chaîne hexadécimale à décoder avec `xxd -r -p`.
Script : [reconstruit.py](reconstruit.py) (non exécuté lors de la résolution, faite à la main).

## À retenir
Lire toutes les sources, vérifier les CRC, révoquer tout secret publié, activer l'inspection ARP dynamique.
