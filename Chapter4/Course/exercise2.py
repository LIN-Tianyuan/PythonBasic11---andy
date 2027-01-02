# 0 + 1 + 2 + ... + 100
# compteur
a = 0
# somme
total = 0
while a < 101:
    # A chaque tour, on ajoute compteur à la somme.
    total = total + a
    print(a)
    a = a + 1
print("La somme des nombres de 0 à 100 est: " + str(total))