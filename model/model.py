import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G = nx.Graph()
        self.sottoG = nx.Graph()

        self.peso = {"autostrada":1,"statale":1.5,"sterrata":2} #peso arco -> distanza*peso_fattore_strada
        self.magazzini = None
        self.soglia = None
        self.path_sopra_soglia = []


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
        self.soglia = soglia
        minori = 0
        maggiori = 0
        for m1,m2,attr in self.G.edges(data=True):
            if attr['weight'] < self.soglia:
                minori += 1
            elif attr['weight'] > self.soglia:
                maggiori += 1
                self.path_sopra_soglia.append([m1,m2,attr])


        return minori, maggiori




#metodi di ricerca di cammino minimo che saranno usati dentro controller.shortest_path
    """Implementare la parte di ricerca del cammino minimo"""

    def sottografo(self):
        self.sottoG.clear()
        for m1, m2, attr in self.G.edges(data=True):
            if attr['weight'] > self.soglia:
                self.sottoG.add_edge(m1, m2, weight=attr['weight'])

#metodi nx
    def shortest_path1(self):
        self.sottografo()
        best_path = []
        best_lenght = None


        lunghezze = dict(nx.all_pairs_dijkstra_path_length(self.sottoG))
        cammini = dict(nx.all_pairs_dijkstra_path(self.sottoG))

        for c in cammini: #c-> magazzino di partenza
            for p in cammini[c]: #magazzino di arrivo
                path = cammini[c][p]
                if len(path) < 3:
                    continue
                lenght = lunghezze[c][p]
                if best_lenght is None or lenght < best_lenght:
                    best_lenght = lenght
                    best_path = path

        return best_path








#metodi ricorsivi
    def shortest_path2(self):
        self.sottografo()
        self.best_path = []
        self.best_length = None

        for nodo in self.sottoG:
            self.ricorsione([nodo],0)


        return self.best_path



    def ricorsione(self, parziale,peso_parziale):
        if len(parziale) >= 3:
            if self.best_length is None or peso_parziale < self.best_length:
                self.best_length = peso_parziale
                self.best_path = list(parziale)

        corrente = parziale[-1]
        for vicino in self.sottoG.neighbors(corrente):
            if vicino not in parziale:
                arco_peso = self.sottoG[corrente][vicino]['weight']
                parziale.append(vicino)
                self.ricorsione(parziale,peso_parziale + arco_peso)
                parziale.pop()