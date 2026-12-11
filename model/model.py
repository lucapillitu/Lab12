import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G = nx.Graph()
        self.peso = {"autostrada":1,"statale":1.5,"sterrata":2} #peso arco -> distanza*peso_fattore_strada

#primo metodo chiamato nel controller -> niente return crea il grafo nel model
    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO

#secondo metodo chiamato nel controller -> ritorna una tupla conil peso min e max di grafi
    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO

#3 metodo chiamato nel controller -> tupla
    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO


#metodi di ricerca di cammino minimo che saranno usati dentro controller.shortest_path
    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
