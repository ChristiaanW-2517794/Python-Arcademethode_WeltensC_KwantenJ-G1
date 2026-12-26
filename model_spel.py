from enum import Enum                          # NIEUW
import random

class Houding(Enum):
    KONT = 1
    RUG = 2                                    # NIEUW


class PinguinModel:
    baan: int
    houding: Houding                           # NIEUW

    def __init__(self):
        self.baan = 2
        self.houding = Houding.KONT            # NIEUW

    def ga_links(self):
        if self.baan > 0:
            self.baan -= 1

    def ga_rechts(self):
        if self.baan < 4:
            self.baan += 1

    def wissel_houding(self):                  # NIEUW
        if self.houding == Houding.KONT:       # NIEUW
            self.houding = Houding.RUG         # NIEUW
        else:                                  # NIEUW
            self.houding = Houding.KONT

class Soort(Enum):
    VISJE = 1
    IJSBLOK = 2

class VoorwerpModel:
    soort : Soort
    baan: int
    rij: int

    def __init__(self, soort: Soort, baan: int):
        self.soort = soort
        self.baan = baan
        self.rij = 9

    def schuif_op(self):
        self.rij -= 1

class SpelModel:
    pinguin: PinguinModel
    voorwerpen: list[VoorwerpModel]
    score: int
    levens: int
    teller: int

    def __init__(self):
        self.reset()

    def reset(self):
        self.pinguin = PinguinModel()
        self.voorwerpen = []
        self.score = 0
        self.levens = 3
        self.teller = 0

    # hier blijven schuif_voorwerpen_op, verwerk_botsingen,
    # vang_visje, ruim_op en maak_voorwerp gewoon staan

    def volgende_stap(self):
        if self.is_afgelopen():
            return
        self.teller += 1
        if self.pinguin.houding == Houding.RUG or self.teller % 2 == 0:
            self.glijd_verder()

    def glijd_verder(self):
        self.schuif_voorwerpen_op()
        self.verwerk_botsingen()
        self.ruim_op()
        self.maak_voorwerp()

    def is_afgelopen(self) -> bool:
        return self.levens == 0