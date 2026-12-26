from enum import Enum                          # NIEUW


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
