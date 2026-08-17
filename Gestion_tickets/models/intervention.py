class Intervention:

    def __init__(
        self,
        id_intervention,
        description,
        date_intervention,
        id_incident,
        id_utilisateur
    ):
        self.id_intervention = id_intervention
        self.description = description
        self.date_intervention = date_intervention
        self.id_incident = id_incident
        self.id_utilisateur = id_utilisateur

    def afficher(self):
        print("========== INTERVENTION ==========")
        print("ID :", self.id_intervention)
        print("Description :", self.description)
        print("Date d'intervention :", self.date_intervention)
        print("ID incident :", self.id_incident)
        print("ID utilisateur :", self.id_utilisateur)