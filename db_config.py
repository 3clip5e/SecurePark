import mysql.connector
from mysql.connector import Error

def create_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='secure_park',
            user='root',
            password=''
        )
        return connection
    except Error as e:
        print(f"Erreur de connexion à la base de données MySQL: {e}")
        return None

def execute_query(connection, query, params=None):
    try:
        cursor = connection.cursor()
        cursor.execute(query, params or ())
        return cursor
    except Error as e:
        print(f"Erreur d'exécution de la requête: {e}")
        return None