import mysql.connector
from database.config import DB_CONFIG


class Connexion:

    def connecter(self):
        try:
            connexion = mysql.connector.connect(**DB_CONFIG)

            return connexion

        except mysql.connector.Error as erreur:
            print("Erreur de connexion :", erreur)
            return None