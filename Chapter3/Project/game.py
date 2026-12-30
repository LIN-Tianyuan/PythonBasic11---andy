# Une boîte à outils pour le hasard
import random
# random.randint(a, b) renvoie un nombre entier au hasard entre a et b, a et b compris.
computer = random.randint(1, 3)
print(computer)
player = int(input("Que voulez-vous jouer? Pierre (1) / Ciseaux (2) / Papier (3)"))
if player == computer:
    print("Egalité!")
elif player == 2:
    print("L'ordinateur gagne !")
elif player == 3:
    print("Le joueur gagne !")
else:
    print("Invalid.")