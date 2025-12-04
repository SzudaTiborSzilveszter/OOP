class Diak:
    def __init__(self, nev, evfolyam, atlag):
        self.nev = str(nev)
        self.evfolyam = int(evfolyam)
        self.atlag = float(atlag.replace(',', '.'))

    def __str__(self):
        return f"Név: {self.nev}, Évfolyam: {self.evfolyam}, Átlag: {self.atlag:.2f}"