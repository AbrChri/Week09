from database.dao import Dao

class Model:

    def __init__(self):
        self.n = None


    def handle_statistiche(self,n):
        lista = Dao.get_handle_statistiche(n)
        return lista

    def programma_ottimo(self, n):
        self.n = int(n)
        self.lista_ottima = []
        self.voto_max = 0

        serate_dict = {}
        for i in range(1, self.n + 1):
            serate_dict[i] = Dao.get_serata_n(i)

        self.ricorsione(serate_dict, indice=1, lista_parziale=[])
        return self.lista_ottima, self.voto_max

    def ricorsione(self, serate_dict, indice, lista_parziale):
        if len(lista_parziale) == self.n:
            if self.soluzione_valida(lista_parziale):
                voto_parziale = 0
                for riga in lista_parziale:
                    voto_parziale += riga.media
                if self.voto_max < voto_parziale:
                    self.voto_max = voto_parziale
                    self.lista_ottima = lista_parziale.copy()
            return

        for j in serate_dict[indice]:
            if self.is_ammissibile(j, lista_parziale):
                lista_parziale.append(j)
                self.ricorsione(serate_dict, indice + 1, lista_parziale)
                lista_parziale.pop()

    def is_ammissibile(self, film, lista_parziale):
        # 1. Nessun film duplicato (se lo stesso film può comparire in più serate)
        if film in lista_parziale:
            return False

        # 2. Due film consecutivi non possono avere lo stesso genere
        if len(lista_parziale) > 0 and film.genere == lista_parziale[-1].genere:
            return False

        # 3. Un genere non può essere scelto più di due volte nell'intero programma
        conteggio_genere = 0
        for f in lista_parziale:
            if f.genere == film.genere:
                conteggio_genere += 1
        if conteggio_genere >= 2:
            return False

        return True

    def soluzione_valida(self, lista_parziale):
        # 1. Il programma deve contenere almeno due film di genere Comedy
        conteggio_comedy = 0
        generi_presenti = set()

        for f in lista_parziale:
            generi_presenti.add(f.genere)
            if f.genere == "Comedy":
                conteggio_comedy += 1

        if conteggio_comedy < 2:
            return False

        # 2. Il programma deve comprendere almeno tre generi diversi
        if len(generi_presenti) < 3:
            return False

        return True