from tuote import Tuote
from ostos import Ostos

class Ostoskori:
    def __init__(self):
        self._tavaroita = 0
        self._hinta = 0
        self._ostokset = []

    def tavaroita_korissa(self):
        return self._tavaroita

    def hinta(self):
        return self._hinta

    def lisaa_tuote(self, lisattava: Tuote):
        for ostos in self._ostokset:
            if ostos.tuote is lisattava:
                ostos.muuta_lukumaaraa(1)
                self._tavaroita += 1
                self._hinta += lisattava.hinta()
                return

        ostos = Ostos(lisattava)
        self._tavaroita += ostos.lukumaara()
        self._hinta += ostos.hinta()
        self._ostokset.append(ostos)

    def poista_tuote(self, poistettava: Tuote):
        for ostos in self._ostokset:
            if ostos.tuote is poistettava:
                ostos.muuta_lukumaaraa(-1)
                self._tavaroita -= 1
                self._hinta -= poistettava.hinta()
                if ostos.lukumaara() == 0:
                    self._ostokset.remove(ostos)
                return

    def tyhjenna(self):
        self._tavaroita = 0
        self._hinta = 0
        self._ostokset = []

    def ostokset(self):
        return self._ostokset
