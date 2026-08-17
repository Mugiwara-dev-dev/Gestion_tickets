class Utilisateur:

    def __init__(self, id_utilisateur, nom, prenom, login, mot_de_passe, role):
        self.id_utilisateur = id_utilisateur
        self.nom = nom
        self.prenom = prenom
        self.login = login
        self.mot_de_passe = mot_de_passe
        self.role = role

    def afficher(self):
        print("========== UTILISATEUR ==========")
        print("ID :", self.id_utilisateur)
        print("Nom :", self.nom)
        print("Prénom :", self.prenom)
        print("Login :", self.login)
        print("Rôle :", self.role)