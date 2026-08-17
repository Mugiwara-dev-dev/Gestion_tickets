from database.connexion import Connexion


connexion = Connexion()
db = connexion.connecter()

if db:
    cursor = db.cursor()

    print("Connexion réussie.")

    # Création de la table utilisateur
    sql_utilisateur = """
    CREATE TABLE IF NOT EXISTS utilisateur (
        id_utilisateur INT AUTO_INCREMENT PRIMARY KEY,
        nom VARCHAR(50) NOT NULL,
        prenom VARCHAR(50) NOT NULL,
        login VARCHAR(50) NOT NULL UNIQUE,
        mot_de_passe VARCHAR(255) NOT NULL,
        role VARCHAR(30) NOT NULL
    )
    """

    cursor.execute(sql_utilisateur)
    print("Table utilisateur vérifiée.")

    # Création de la table incident
    sql_incident = """
    CREATE TABLE IF NOT EXISTS incident (
        id_incident INT AUTO_INCREMENT PRIMARY KEY,
        titre VARCHAR(100) NOT NULL,
        description TEXT NOT NULL,
        date_creation DATETIME NOT NULL,
        statut VARCHAR(30) NOT NULL,
        priorite VARCHAR(30) NOT NULL,
        id_utilisateur INT NOT NULL,

        FOREIGN KEY (id_utilisateur)
        REFERENCES utilisateur(id_utilisateur)
    )
    """

    cursor.execute(sql_incident)
    print("Table incident vérifiée.")

    # Création de la table intervention
    sql_intervention = """
    CREATE TABLE IF NOT EXISTS intervention (
        id_intervention INT AUTO_INCREMENT PRIMARY KEY,
        description TEXT NOT NULL,
        date_intervention DATETIME NOT NULL,
        id_incident INT NOT NULL,
        id_utilisateur INT NOT NULL,

        FOREIGN KEY (id_incident)
        REFERENCES incident(id_incident),

        FOREIGN KEY (id_utilisateur)
        REFERENCES utilisateur(id_utilisateur)
    )
    """

    cursor.execute(sql_intervention)
    db.commit()

    print("Table intervention créée avec succès !")

    cursor.close()
    db.close()

    print("Connexion fermée.")