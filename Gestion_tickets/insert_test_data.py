from database.connexion import Connexion


connexion = Connexion()
db = connexion.connecter()

if db:
    cursor = db.cursor()

    sql = """
    INSERT INTO utilisateur
    (nom, prenom, login, mot_de_passe, role)
    VALUES
    (%s, %s, %s, %s, %s)
    """

    utilisateurs = [
        ("Diop", "Moussa", "moussa", "1234", "Administrateur"),
        ("Ndiaye", "Fatou", "fatou", "1234", "Technicien"),
        ("Fall", "Ibrahima", "ibrahima", "1234", "Utilisateur")
    ]

    cursor.executemany(sql, utilisateurs)
    db.commit()

    print("Utilisateurs ajoutés avec succès !")

    cursor.close()
    db.close()

    print("Connexion fermée.")