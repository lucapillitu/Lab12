
from database.DB_connect import DBConnect
from model.magazzino import Magazzino


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.


    """
    #tramite la lista di tratte, creo gli archi tra i nodi nel grafo
    @staticmethod
    def get_rotte(anno):
        cnx = DBConnect.get_connection()
        tratte = []

        if cnx is None:
            print("Errore di connessione al db")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = ("SELECT id_magazzino1 AS m1, id_magazzino2 AS m2, distanza, tipo_strada FROM rotta r WHERE anno<=%s")

        try :
            cursor.execute(query, (anno,))

            for row in cursor:
                tratte.append([row["m1"], row["m2"], float(row["distanza"]), row["tipo_strada"]])

        except Exception as e:
            print(f"Errore durante l'esecuzione della query 'rotte': {e}")
            tratte = None

        finally:
            cursor.close()
            cnx.close()
        return tratte



    #prende i nodi -> prende i magazzini per creare i nodi del grafo
    @staticmethod
    def get_nodi():

        cnx = DBConnect.get_connection()
        nodi = {} #dizionario di oggetti magazzino

        if cnx is None:
            print("Errore di connessione al db")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = "SELECT id, nome, citta,superficie,capienza, attivo FROM magazzino m "

        try :
            cursor.execute(query)

            for row in cursor:
                nodi[int(row["id"])] = Magazzino(int(row["id"]),
                                                 row["nome"],row["citta"],float(row["superficie"]),
                                                 int(row["capienza"]),bool(row["attivo"]))

        except Exception as e:
            print(f"Errore durante l'esecuzione della query 'nodi' : {e}")
            return None
        finally:
            cursor.close()
            cnx.close()
        return nodi