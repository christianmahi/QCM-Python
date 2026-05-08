print("QCM Python débutant")

def poser_question(question, choix_a, choix_b, choix_c, choix_d, bonne_reponse):
    print()
    print(question)
    print("A. " + choix_a)
    print("B. " + choix_b)
    print("C. " + choix_c)
    print("D. " + choix_d)

    reponse = ""

    while reponse not in ["a", "b", "c", "d"]:
        reponse = input("La réponse est : ")
        reponse = reponse.lower()

        if reponse not in ["a", "b", "c", "d"]:
            print("Il faut taper a, b, c ou d")

    if reponse == bonne_reponse:
        print("Bonne réponse")
        return 1
    else:
        print("Mauvaise réponse")
        return 0


score = 0

score = score + poser_question(
    "Que renvoie toujours input() ?",
    "Un nombre entier",
    "Une chaîne de caractères",
    "Un booléen",
    "Une liste",
    "b"
)

score = score + poser_question(
    "Quelle instruction permet d’afficher du texte dans le terminal ?",
    "show()",
    "display()",
    "print()",
    "input()",
    "c"
)

score = score + poser_question(
    "Que fait int('20') ?",
    "Transforme le texte '20' en nombre entier",
    "Transforme le nombre 20 en texte",
    "Affiche 20",
    "Crée une erreur",
    "a"
)

score = score + poser_question(
    "Quel symbole signifie différent de en Python ?",
    "==",
    "!=",
    ">=",
    "<>",
    "b"
)

score = score + poser_question(
    "Que fait une boucle while ?",
    "Elle exécute du code une seule fois",
    "Elle répète du code tant qu’une condition est vraie",
    "Elle affiche une variable",
    "Elle transforme un texte en nombre",
    "b"
)

score = score + poser_question(
    "Quand cette boucle s’arrête-elle ? while mot_de_passe != 'admin'",
    "Quand l’utilisateur tape n’importe quoi",
    "Quand l’utilisateur tape admin",
    "Quand l’utilisateur tape une chaîne vide",
    "Jamais",
    "b"
)

score = score + poser_question(
    "À quoi sert try / except ?",
    "À répéter une boucle",
    "À créer une fonction",
    "À gérer les erreurs",
    "À afficher une variable",
    "c"
)

score = score + poser_question(
    "Que fait return dans une fonction ?",
    "Il affiche une valeur",
    "Il renvoie une valeur",
    "Il crée une variable globale",
    "Il arrête tout le programme",
    "b"
)

score = score + poser_question(
    "Quelle méthode permet de mettre une réponse en minuscule ?",
    "lower()",
    "upper()",
    "int()",
    "print()",
    "a"
)

score = score + poser_question(
    "Que contient i dans for i in range(0, 3) ?",
    "1, 2, 3",
    "0, 1, 2",
    "0, 1, 2, 3",
    "3 seulement",
    "b"
)

score = score + poser_question(
    "Quelle condition teste si une personne est majeure ?",
    "age < 18",
    "age == 18",
    "age >= 18",
    "age != 18",
    "c"
)

score = score + poser_question(
    "Quelle ligne crée correctement une variable prenom contenant Jean ?",
    "prenom == Jean",
    "prenom = Jean",
    "prenom = 'Jean'",
    "'prenom' = Jean",
    "c"
)

print()
print("Score final : " + str(score) + " / 12")