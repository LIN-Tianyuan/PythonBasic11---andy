# 1. str: la chaîne de caractères
# tout ce qui est entre guillemets, simples, doubles ou triples
first_name = 'Andy'
last_name = 'Mu'
print(first_name + " " + last_name)

# 2. int: les entiers
print(666)

print('60euro')
print("60" + "40")
print(60 + 40)
print("---------------")
# Addition
print(10 + 20)
# Soustraction
print(10 - 20)
# Multiplication
print(10 * 20)
# Division
print(10 / 20)
# Division entière(le quotient)
print(9 // 2)
# 9 ➗ 2 = 4 …… 1
# Modulo(le reste)
print(9 % 2)
# Puissance 2 * 2 * 2
print(2 ** 3)
print(2 * 3)

# 18 / 4 = 4 …… 2
print(18 // 4)
print(18 % 4)
print("---------------")

# 3. float: les nombres décimaux
print(0.55)
print(0.55 + 0.3)
# Python ne calcule pas les nombres décimaux comme nous
# Il les transforme d'abord en binaire(avec seulement des 0 et des 1)
# Mais 0,55 et 0,3 ne peuvent pas s'écrire exactement en binaire
# Ils sont arrondis
# Python fait le calcul en binaire
# puis reconvertit le résultat en nombre décimal pour l'afficher
# A cause des arrondis, une petite queue apparaît après la virgule.

print("---------------")
# 4. vérifier le type d'une donnée, on utilise type()
print(type(42))
print(type('42'))
print(type(42.0))

print("---------------")
weight = 7.5
# int() transforme une donnée en nombre entier.
# int() n'arrondit pas.
# Il supprime la partie décimale
# int(7.5) donne 7
# int(7.9) donne 7
print(int(weight))
