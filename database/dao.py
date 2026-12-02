from database.DB_connect import DBConnect
from model.film import Film
from model.Genere import Genere

class Dao:
    @staticmethod
    def get_all_film():
        """Query di esempio, non utilizzata dalle funzionalità dell'esercizio."""
        cnx = DBConnect.get_connection()
        try:
            cursor = cnx.cursor(dictionary=True)
            try:
                cursor.execute('''SELECT id, titolo, genere, serata,
                                         numero_voti, somma_voti
                                  FROM film ORDER BY id''')

                result = []
                for r in cursor:
                    film = Film(r['id'], r['titolo'], r['genere'], r['serata'], r['numero_voti'], float(r['somma_voti']))
                    result.append(film)
                return result

            finally:
                cursor.close()
        finally:
            cnx.close()



    @staticmethod
    def get_handle_statistiche(n):
        cnx = DBConnect.get_connection()

        try:
            cursor = cnx.cursor(dictionary=True)
            try:
                query = ('''SELECT genere, sum(numero_voti) as n_voti, sum(somma_voti) as somma_voti
                FROM film
                WHERE serata <= %s
                GROUP BY genere''')
                cursor.execute(query,(n,))

                result = []
                for riga in cursor:
                    result.append(Genere(riga["genere"], float(riga["somma_voti"]/riga["n_voti"])))

                return result
            finally:
                cursor.close()
        finally:
            cnx.close()



    @staticmethod
    def get_serata_n(indice):
        cnx = DBConnect.get_connection()

        try:
            cursor = cnx.cursor(dictionary=True)
            try:
                query = ('''SELECT * 
                FROM film
                WHERE serata = %s''')
                cursor.execute(query, (indice,))

                result = []
                for r in cursor:
                    film = Film(r['id'], r['titolo'], r['genere'], r['serata'], r['numero_voti'],
                                float(r['somma_voti']))
                    result.append(film)
                return result
            finally:
                cursor.close()
        finally:
            cnx.close()
