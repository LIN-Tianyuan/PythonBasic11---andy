price_str = input("Veuillez entrer le prix des pommes: ")
weight_str = input("Veuillez entrer le poids des pommes: ")
price = float(price_str)
weight = float(weight_str)
money = price * weight
print("Vous devez payer " + str(money) + " euros.")