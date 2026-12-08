alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
a = 5
b = 4

message = input("Message à chiffrer : ").upper()
resultat = ""

for lettre in message:
    if lettre in alphabet:
        x = alphabet.index(lettre)
        resultat += alphabet[(a * x + b) % 26]
    else:
        resultat += lettre

print("Message chiffré :", resultat)


alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
a = 5
b = 4
inverse = 21   # car (5 * 21) % 26 = 1

message = input("Message à déchiffrer : ").upper()
resultat = ""

for lettre in message:
    if lettre in alphabet:
        y = alphabet.index(lettre)
        resultat += alphabet[(inverse * (y - b)) % 26]
    else:
        resultat += lettre

print("Message déchiffré :", resultat)