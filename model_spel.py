class PinguinModel:
    def __init__(self):
        baan: int
        self.baan = 2

    def ga_links(self):
        if self.baan > 0:
            self.baan -= 1



    def ga_rechts(self):
        if self.baan < 4:
            self.baan += 1

