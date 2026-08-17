class Incident:

    def __init__(
        self,
        id_incident,
        titre,
        description,
        date_creation,
        statut,
        priorite,
        id_utilisateur
    ):
        self.id_incident = id_incident
        self.titre = titre
        self.description = description
        self.date_creation = date_creation
        self.statut = statut
        self.priorite = priorite
        self.id_utilisateur = id_utilisateur

    def afficher(self):
        print("========== INCIDENT ==========")
        print("ID :", self.id_incident)
        print("Titre :", self.titre)
        print("Description :", self.description)
        print("Date de création :", self.date_creation)
        print("Statut :", self.statut)
        print("Priorité :", self.priorite)
        print("ID utilisateur :", self.id_utilisateur)