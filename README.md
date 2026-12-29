# Reverse

Travailler sur une copie et exécuter les binaires inconnus dans une VM isolée.

## portes (ELF)
Cent portes, une seule est la bonne.
1. `file`, `strings -n 6`, `nm -C` : binaire non strippé, fonctions `main` et `verifie`. Les 100 chaînes visibles sont des leurres.
2. `main` compare l'argument aux leurres, puis appelle `verifie`.
3. `verifie` exige 26 caractères et teste 4 blocs de 8 octets : `bloc XOR cle == constante` (clé dans `.data`, 0x5020).
4. Inversion : `bloc = constante XOR cle`, en petit-boutiste. Script : [portes.py](portes.py)

## chat (UPX + empreinte 64 bits)
24 sauts H ou B.
1. `upx -d chat -o chat_unpacked`
2. `nm` et `objdump` : fonctions `empreinte`, `graine`, `dechiffre`, données `COFFRE`.
3. Seulement 2^24 chemins : force brute en C. Script : [chat.c](chat.c) (`gcc -O2 chat.c -o chat_solve && ./chat_solve`)

Le flag est chiffré avec le chemin : forcer le saut avec gdb ne suffit pas.

## tambour (UPX, anti-debug, VM)
32 caractères attendus.
1. `upx -d tambour -o tambour_unpacked` : pas de symboles.
2. `ptrace(PTRACE_TRACEME)` bloque gdb et strace : analyse statique.
3. Bytecode à 0x2240 :

| Opcode | Effet |
|---|---|
| `3c k` | charge le bloc k (16 octets) |
| `7a k` | XOR avec la clé de ronde k |
| `19` | S-box AES |
| `e2` | permutation personnalisée (remplace ShiftRows) |
| `55` | MixColumns |
| `9d k` | compare au bloc attendu k |
| `00` | fin |

4. Mini-AES à 4 rondes, inversée ronde par ronde. Script : [tambour.py](tambour.py)

## À retenir
Commencer par `file` et `strings`, se méfier des chaînes visibles, préférer l'analyse statique face à l'anti-debug.
