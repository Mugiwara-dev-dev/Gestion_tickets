from menu.auth import Auth


class MenuPrincipal:

    def afficher(self):
        print()
        print("======================================")
        print("       GESTION DES TICKETS INCIDENTS")
        print("======================================")
        print("1. Se connecter")
        print("2. Quitter")
        print("======================================")

    def lancer(self):
        while True:
            self.afficher()

            choix = input("Votre choix : ")

            if choix == "1":
                auth = Auth()
                auth.se_connecter()

            elif choix == "2":
                print("Au revoir !")
                break

            else:
                print("Choix invalide. Veuillez réessayer.")