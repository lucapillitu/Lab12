import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G = nx.Graph()
        self.peso = {"autostrada":1,"statale":1.5,"sterrata":2} #peso arco -> distanza*peso_fattore_strada
        self.magazzini = None


    def popola_magazzini(self):
        if self.magazzini is None :
            self.magazzini = DAO.get_nodi()


#primo metodo chiamato nel controller -> niente return crea il grafo nel model
    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.popola_magazzini()
        self.G.clear()
        tratte = DAO.get_rotte(year)

        for t in tratte:
            self.G.add_edge(self.magazzini[t[0]], self.magazzini[t[1]],
                            weight=t[2]*self.peso[t[3]])





#secondo metodo chiamato nel controller -> ritorna una tupla con il peso min e max di grafi
    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        pesi = [attr["weight"] for m1,m2,attr in self.G.edges(data=True)]
        if not pesi:
            return None,None
        return min(pesi), max(pesi)





#3 metodo chiamato nel controller -> tupla
    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        minori = 0
        maggiori = 0
        for m1,m2,attr in self.G.edges(data=True):
            if attr['weight'] < soglia:
                minori += 1
            elif attr['weight'] > soglia:
                maggiori += 1

        return minori, maggiori








#metodi di ricerca di cammino minimo che saranno usati dentro controller.shortest_path
    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
