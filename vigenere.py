alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
cle = "E"   # E = 4

message = input("Message à chiffrer : ").upper()
resultat = ""
i = 0       # position dans la clé

for lettre in message:
    if lettre in alphabet:
        x = alphabet.index(lettre)
        k = alphabet.index(cle[i % len(cle)])
        resultat += alphabet[(x + k) % 26]
        i += 1
    else:
        resultat += lettre

print("Message chiffré :", resultat)



alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
cle = "E"   # la même clé qu'au chiffrement

message = input("Message à déchiffrer : ").upper()
resultat = ""
i = 0

for lettre in message:
    if lettre in alphabet:
        y = alphabet.index(lettre)
        k = alphabet.index(cle[i % len(cle)])
        resultat += alphabet[(y - k) % 26]
        i += 1
    else:
        resultat += lettre

print("Message déchiffré :", resultat)