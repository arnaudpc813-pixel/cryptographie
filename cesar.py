alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
cle = 4

message = input("Message à chiffrer : ").upper()
resultat = ""

for lettre in message:
    if lettre in alphabet:
        position = alphabet.index(lettre)
        resultat += alphabet[(position + cle) % 26]
    else:
        resultat += lettre

print("Message chiffré :", resultat)

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
cle = 4

message = input("Message à déchiffrer : ").upper()
resultat = ""

for lettre in message:
    if lettre in alphabet:
        position = alphabet.index(lettre)
        resultat += alphabet[(position - cle) % 26]
    else:
        resultat += lettre

print("Message déchiffré :", resultat)