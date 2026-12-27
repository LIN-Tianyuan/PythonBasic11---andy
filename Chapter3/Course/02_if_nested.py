score = int(input("Veuillez entrer votre note: "))
if score >= 60:
    print("Vous avez réussi.")
    if score >= 80:
        print("Vous êtes excellent!")
    else:
        print("Vous êtes dans la moyenne.")
else:
    print("Vous avez échoué.")
    if score < 30:
        print("Résultat très insuffisant.")
    else:
        print("Continuez vos efforts!")