from enum import Enum
import random


class Houding(Enum):
    KONT = 1
    RUG = 2


class PinguinModel:
    RAND = 4
    ZIJSNELHEID = 5
    TRAAG = 11
    SNEL = 16
    MAX_ENERGIE = 100
    MIN_ENERGIE = 20

    x: float
    richting: int
    houding: Houding
    energie: float

    def __init__(self):
        self.x = 0
        self.richting = 0
        self.houding = Houding.KONT
        self.energie = self.MAX_ENERGIE

    def stuur(self, richting: int):
        self.richting = richting

    def beweeg(self, tijd: float):
        nieuwe_x = self.x + self.richting * self.ZIJSNELHEID * tijd
        if -self.RAND <= nieuwe_x <= self.RAND:
            self.x = nieuwe_x

    def wissel_houding(self):
        if self.houding == Houding.KONT and self.energie > self.MIN_ENERGIE:
            self.houding = Houding.RUG
        else:
            self.houding = Houding.KONT

    def werk_energie_bij(self, tijd: float):
        if self.houding == Houding.RUG:
            self.energie -= 25 * tijd
            if self.energie <= 0:
                self.energie = 0
                self.houding = Houding.KONT
        else:
            self.energie += 15 * tijd
            if self.energie > self.MAX_ENERGIE:
                self.energie = self.MAX_ENERGIE

    def geef_snelheid(self) -> int:
        if self.houding == Houding.RUG:
            return self.SNEL
        else:
            return self.TRAAG


class Soort(Enum):
    VISJE = 1
    IJSBLOK = 2
    HARTJE = 3  # HARTJE


class VoorwerpModel:
    START = 30

    soort: Soort
    x: float
    afstand: float

    def __init__(self, soort: Soort, x: float):
        self.soort = soort
        self.x = x
        self.afstand = self.START

    def schuif_op(self, stap: float):
        self.afstand -= stap

    def raakt(self, pinguin: PinguinModel) -> bool:
        verschil = self.x - pinguin.x
        return -0.5 < self.afstand < 0.5 and -0.9 < verschil < 0.9


class VlokModel:
    # x en y gaan van 0 tot 100: (0, 0) is linksonder, (100, 100) rechtsboven.
    x: float
    y: float
    grootte: int

    def __init__(self):
        self.x = random.uniform(0, 100)
        self.y = random.uniform(0, 100)
        self.grootte = random.randint(2, 5)

    def val(self, stap: float):
        self.y -= stap * self.grootte * 0.5
        if self.y < 0:
            self.y = 100
            self.x = random.uniform(0, 100)


class SpelModel:
    TUSSENRUIMTE = 3
    VOORBIJ = -2.3
    MAX_LEVEL = 6
    SCHUDDUUR = 0.5
    AANTAL_VLOKKEN = 40
    MAX_LEVENS = 3  # HARTJE
    HART_SCORE = 120  # HARTJE
    HART_KANS = 300  # HARTJE

    pinguin: PinguinModel
    voorwerpen: list[VoorwerpModel]
    score: int
    levens: int
    tot_volgende: float
    schudtijd: float
    vlokken: list[VlokModel]

    def __init__(self):
        self.reset()

    def reset(self):
        self.pinguin = PinguinModel()
        self.voorwerpen = []
        self.score = 0
        self.levens = self.MAX_LEVENS  # HARTJE
        self.tot_volgende = 0
        self.schudtijd = 0
        self.vlokken = []
        for i in range(self.AANTAL_VLOKKEN):
            self.vlokken.append(VlokModel())

    def volgende_stap(self, tijd: float):
        if self.is_afgelopen():
            return
        if self.schudtijd > 0:
            self.schudtijd -= tijd
        stap = self.pinguin.geef_snelheid() * self.geef_versnelling() * tijd
        self.pinguin.beweeg(tijd)
        self.pinguin.werk_energie_bij(tijd)
        self.schuif_voorwerpen_op(stap)
        self.verwerk_botsingen()
        self.vul_aan(stap)
        for vlok in self.vlokken:
            vlok.val(stap)

    def schuif_voorwerpen_op(self, stap: float):
        for voorwerp in self.voorwerpen:
            voorwerp.schuif_op(stap)

    def verwerk_botsingen(self):
        over = []
        for voorwerp in self.voorwerpen:
            if voorwerp.raakt(self.pinguin):
                self.verwerk_treffer(voorwerp)
            elif voorwerp.afstand > self.VOORBIJ:
                over.append(voorwerp)
        self.voorwerpen = over

    def verwerk_treffer(self, voorwerp: VoorwerpModel):
        if voorwerp.soort == Soort.VISJE:
            self.vang_visje()
        elif voorwerp.soort == Soort.HARTJE:  # HARTJE
            self.pak_hartje()  # HARTJE
        else:
            self.levens -= 1
            self.schudtijd = self.SCHUDDUUR

    def vang_visje(self):
        if self.pinguin.houding == Houding.RUG:
            self.score += 2
        else:
            self.score += 1

    def pak_hartje(self):  # HARTJE
        if self.levens < self.MAX_LEVENS:  # HARTJE
            self.levens += 1  # HARTJE

    def vul_aan(self, stap: float):
        self.tot_volgende -= stap
        if self.tot_volgende <= 0:
            self.maak_voorwerp()
            self.tot_volgende = self.TUSSENRUIMTE

    def maak_voorwerp(self):
        x = random.uniform(-PinguinModel.RAND, PinguinModel.RAND)
        soort = self.kies_soort()  # HARTJE
        # Het nieuwe voorwerp ligt het verst weg en komt vooraan in de lijst.
        nieuwe_lijst = [VoorwerpModel(soort, x)]
        nieuwe_lijst.extend(self.voorwerpen)
        self.voorwerpen = nieuwe_lijst

    def kies_soort(self) -> Soort:  # HARTJE
        if self.score >= self.HART_SCORE and random.randint(1, self.HART_KANS) == 1:  # HARTJE
            return Soort.HARTJE  # HARTJE
        elif random.randint(1, 2) == 1:  # HARTJE
            return Soort.VISJE  # HARTJE
        else:  # HARTJE
            return Soort.IJSBLOK  # HARTJE

    def geef_level(self) -> int:
        level = self.score // 25 + 1
        if level > self.MAX_LEVEL:
            return self.MAX_LEVEL
        else:
            return level

    def geef_versnelling(self) -> float:
        return 1 + 0.2 * (self.geef_level() - 1)

    def moet_schudden(self) -> bool:
        return self.schudtijd > 0 and not self.is_afgelopen()

    def is_afgelopen(self) -> bool:
        return self.levens == 0
