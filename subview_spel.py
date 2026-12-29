import arcade
from PIL import Image, ImageDraw

from model_spel import Houding, PinguinModel, SpelModel, VlokModel, VoorwerpModel


# We kijken van achter de pinguïn de helling af.
# Afstand 0 is dus vlakbij (onderaan) en afstand 30 is ver weg (bovenaan, klein).
# In Pillow ligt (0, 0) linksboven en wordt y groter naar beneden.
# Wat je eerst tekent, ligt achteraan.


class AchtergrondSubview(arcade.Sprite):
    def __init__(self):
        super().__init__()
        self.refresh()

    def refresh(self):
        image = Image.new("RGBA", (500, 700), "lightskyblue")
        draw = ImageDraw.Draw(image)

        # Wolkjes: elk wolkje is 3 witte ellipsen die overlappen
        for x, y in [(40, 60), (210, 30), (370, 80)]:
            draw.ellipse((x, y + 15, x + 50, y + 45), fill="white")
            draw.ellipse((x + 20, y, x + 70, y + 45), fill="white")
            draw.ellipse((x + 45, y + 15, x + 95, y + 45), fill="white")

        # Bergen met sneeuw op de top
        draw.polygon([(-25, 232), (60, 152), (145, 232)], fill="lightsteelblue")
        draw.polygon([(40, 171), (60, 152), (80, 171)], fill="white")
        draw.polygon([(300, 232), (400, 162), (500, 232)], fill="lightsteelblue")
        draw.polygon([(376, 179), (400, 162), (424, 179)], fill="white")
        draw.polygon([(100, 232), (210, 122), (320, 232)], fill="lightsteelblue")
        draw.polygon([(184, 148), (210, 122), (236, 148)], fill="white")

        # Sneeuw naast de helling
        draw.rectangle((0, 232, 500, 700), fill="white")

        self.texture = arcade.Texture(image)


class HellingSubview(arcade.Sprite):
    model: PinguinModel

    def __init__(self, model: PinguinModel):
        super().__init__()
        self.model = model
        self.refresh()

    def refresh(self):
        image = Image.new("RGBA", (500, 468), (255, 255, 255, 0))
        draw = ImageDraw.Draw(image)

        # 8 stroken: in de verte 14 pixels breed, onderaan 118 pixels breed.
        # Ze schuiven mee met de pinguïn, zodat hij in het midden blijft.
        for strook in range(8):
            if strook % 2 == 0:
                kleur = "aliceblue"
            else:
                kleur = "lavender"
            links = strook - 4 - self.model.x
            boven = 250 + links * 14
            onder = 250 + links * 118
            draw.polygon([(boven, 0), (boven + 14, 0),
                          (onder + 118, 468), (onder, 468)], fill=kleur)

        self.texture = arcade.Texture(image)


class PinguinSubview(arcade.Sprite):
    model: PinguinModel

    def __init__(self, model: PinguinModel):
        super().__init__()
        self.model = model
        self.refresh()

    def refresh(self):
        # De pinguïn is altijd even ver van ons, dus hij is altijd even groot.
        image = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)

        if self.model.houding == Houding.KONT:
            self.teken_kont(draw)
        else:
            self.teken_rug(draw)

        self.texture = arcade.Texture(image)

    def teken_kont(self, draw: ImageDraw.ImageDraw):
        # Hij zit op zijn kont: we zien zijn rug en achterhoofd.
        # Poten
        draw.ellipse((14, 82, 40, 98), fill="orange")
        draw.ellipse((60, 82, 86, 98), fill="orange")
        # Vleugels
        draw.polygon([(28, 46), (4, 70), (28, 72)], fill="midnightblue")
        draw.polygon([(72, 46), (96, 70), (72, 72)], fill="midnightblue")
        # Lijf met glans en staart
        draw.ellipse((22, 34, 78, 96), fill="midnightblue")
        draw.ellipse((30, 42, 58, 84), fill="darkslateblue")
        draw.polygon([(42, 86), (58, 86), (50, 99)], fill="black")
        # Hoofd met glans
        draw.ellipse((30, 4, 70, 44), fill="midnightblue")
        draw.ellipse((36, 8, 54, 26), fill="darkslateblue")

    def teken_rug(self, draw: ImageDraw.ImageDraw):
        # Hij ligt op zijn rug: poten vooruit, hoofd naar ons toe.
        # Poten
        draw.ellipse((28, 2, 46, 24), fill="orange")
        draw.ellipse((54, 2, 72, 24), fill="orange")
        # Vleugels
        draw.polygon([(28, 34), (2, 52), (28, 56)], fill="midnightblue")
        draw.polygon([(72, 34), (98, 52), (72, 56)], fill="midnightblue")
        # Lijf en buik
        draw.ellipse((22, 14, 78, 80), fill="midnightblue")
        draw.ellipse((30, 16, 70, 70), fill="white")
        # Hoofd met wit gezicht
        draw.ellipse((29, 56, 71, 98), fill="midnightblue")
        draw.ellipse((36, 58, 64, 82), fill="white")
        # Ogen en snavel
        draw.circle((43, 72), 2, fill="black")
        draw.circle((57, 72), 2, fill="black")
        draw.polygon([(44, 66), (56, 66), (50, 54)], fill="orange")


class VisjeSubview(arcade.Sprite):
    GROOTTE = 0.9

    model: VoorwerpModel
    factor: float

    def __init__(self, model: VoorwerpModel):
        super().__init__()
        self.model = model
        self.refresh()

    def refresh(self):
        # f is groot vlakbij en wordt kleiner als het visje verder weg is.
        self.factor = 1 / (1 + 0.28 * self.model.afstand)
        f = self.factor * self.GROOTTE

        image = Image.new("RGBA", (int(100 * f), int(100 * f)), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)

        # Staart en rugvin
        draw.polygon([(64 * f, 65 * f), (88 * f, 46 * f), (88 * f, 84 * f)],
                     fill="orangered")
        draw.polygon([(36 * f, 50 * f), (58 * f, 50 * f), (54 * f, 36 * f)],
                     fill="orangered")
        # Lijf
        draw.ellipse((14 * f, 46 * f, 72 * f, 84 * f), fill="orange")
        # Zijvin
        draw.polygon([(44 * f, 66 * f), (58 * f, 60 * f), (58 * f, 74 * f)],
                     fill="orangered")
        # Oog
        draw.circle((29 * f, 61 * f), 6 * f, fill="white")
        draw.circle((28 * f, 61 * f), 3 * f, fill="black")

        self.texture = arcade.Texture(image)


class IjsblokSubview(arcade.Sprite):
    GROOTTE = 1.9

    model: VoorwerpModel
    factor: float

    def __init__(self, model: VoorwerpModel):
        super().__init__()
        self.model = model
        self.refresh()

    def refresh(self):
        # f is groot vlakbij en wordt kleiner als het ijsblok verder weg is.
        self.factor = 1 / (1 + 0.28 * self.model.afstand)
        f = self.factor * self.GROOTTE

        image = Image.new("RGBA", (int(100 * f), int(100 * f)), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)

        # Hele ijsberg
        draw.polygon([(4 * f, 98 * f), (18 * f, 56 * f), (32 * f, 46 * f),
                      (48 * f, 12 * f), (64 * f, 38 * f), (80 * f, 54 * f),
                      (96 * f, 98 * f)], fill="deepskyblue")
        # Schaduwkant rechts
        draw.polygon([(48 * f, 12 * f), (64 * f, 38 * f), (80 * f, 54 * f),
                      (96 * f, 98 * f), (58 * f, 98 * f), (62 * f, 62 * f)],
                     fill="steelblue")
        # Sneeuw op de top
        draw.polygon([(48 * f, 12 * f), (64 * f, 38 * f), (56 * f, 48 * f),
                      (48 * f, 38 * f), (40 * f, 48 * f), (35 * f, 40 * f)],
                     fill="white")

        self.texture = arcade.Texture(image)


class HartjeSubview(arcade.Sprite):
    GROOTTE = 0.9

    model: VoorwerpModel
    factor: float

    def __init__(self, model: VoorwerpModel):
        super().__init__()
        self.model = model
        self.refresh()

    def refresh(self):
        # f is groot vlakbij en wordt kleiner als het hartje verder weg is.
        self.factor = 1 / (1 + 0.28 * self.model.afstand)
        f = self.factor * self.GROOTTE

        image = Image.new("RGBA", (int(100 * f), int(100 * f)), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)

        # Twee cirkels en een driehoek vormen samen een hart
        draw.circle((33 * f, 42 * f), 19 * f, fill="crimson")
        draw.circle((67 * f, 42 * f), 19 * f, fill="crimson")
        draw.polygon([(17 * f, 52 * f), (83 * f, 52 * f), (50 * f, 94 * f)],
                     fill="crimson")
        draw.rectangle((36 * f, 38 * f, 64 * f, 54 * f), fill="crimson")
        # Glans
        draw.circle((28 * f, 36 * f), 6 * f, fill="white")

        self.texture = arcade.Texture(image)


class VlokSubview(arcade.Sprite):
    model: VlokModel

    def __init__(self, model: VlokModel):
        super().__init__()
        self.model = model
        self.refresh()

    def refresh(self):
        image = Image.new("RGBA", (14, 14), (255, 255, 255, 0))
        draw = ImageDraw.Draw(image)
        draw.circle((7, 7), self.model.grootte, fill="white", outline="lightsteelblue")
        self.texture = arcade.Texture(image)


class InfoSubview(arcade.Sprite):
    model: SpelModel

    def __init__(self, model: SpelModel):
        super().__init__()
        self.model = model
        self.refresh()

    def refresh(self):
        image = Image.new("RGBA", (500, 40), (255, 255, 255, 0))
        draw = ImageDraw.Draw(image)
        draw.text((15, 8), f"Score: {self.model.score}", fill="midnightblue", font_size=22)
        for i in range(self.model.MAX_LEVENS):
            if i < self.model.levens:
                kleur = "crimson"
            else:
                kleur = "lightsteelblue"
            self.teken_hart(draw, 390 + i * 34, kleur)
        self.teken_energie(draw)
        self.texture = arcade.Texture(image)

    def teken_hart(self, draw: ImageDraw.ImageDraw, x: int, kleur: str):
        draw.circle((x + 7, 13), 7, fill=kleur)
        draw.circle((x + 19, 13), 7, fill=kleur)
        draw.polygon([(x + 1, 17), (x + 25, 17), (x + 13, 32)], fill=kleur)

    def teken_energie(self, draw: ImageDraw.ImageDraw):
        energie = self.model.pinguin.energie
        if energie > self.model.pinguin.MIN_ENERGIE:
            kleur = "orange"
        else:
            kleur = "red"
        draw.rectangle((200, 10, 300, 30), fill="white")
        draw.rectangle((200, 10, 200 + energie, 30), fill=kleur)
        draw.rectangle((200, 10, 300, 30), outline="midnightblue", width=2)
        draw.text((250, 20), "Energie", fill="midnightblue", font_size=14, anchor="mm")


class StartSubview(arcade.Sprite):
    def __init__(self):
        super().__init__()
        self.refresh()

    def refresh(self):
        image = Image.new("RGBA", (400, 330), (255, 255, 255, 0))
        draw = ImageDraw.Draw(image)
        draw.rounded_rectangle((0, 0, 399, 329), 20, fill="midnightblue")
        draw.text((200, 45), "IJspret", fill="white", font_size=40, anchor="mm")
        draw.text((200, 90), "Vang de visjes, ontwijk de ijsbergen!", fill="orange", font_size=18, anchor="mm")

        draw.text((40, 125), "Links / rechts", fill="white", font_size=18)
        draw.text((190, 125), "sturen", fill="lightskyblue", font_size=18)
        draw.text((40, 160), "Omlaag", fill="white", font_size=18)
        draw.text((190, 160), "op je rug of je kont", fill="lightskyblue", font_size=18)
        draw.text((40, 195), "R", fill="white", font_size=18)
        draw.text((190, 195), "opnieuw", fill="lightskyblue", font_size=18)

        draw.text((200, 245), "Op je rug: sneller en dubbele punten,", fill="white", font_size=16, anchor="mm")
        draw.text((200, 265), "maar het kost energie.", fill="white", font_size=16, anchor="mm")
        draw.text((200, 300), "Druk op ENTER om te starten", fill="orange", font_size=20, anchor="mm")
        self.texture = arcade.Texture(image)


class EindeSubview(arcade.Sprite):
    model: SpelModel

    def __init__(self, model: SpelModel):
        super().__init__()
        self.model = model
        self.refresh()

    def refresh(self):
        image = Image.new("RGBA", (360, 180), (255, 255, 255, 0))
        draw = ImageDraw.Draw(image)
        draw.rounded_rectangle((0, 0, 359, 179), 20, fill="midnightblue")
        draw.text((180, 45), "Game over!", fill="white", font_size=36, anchor="mm")
        draw.text((180, 95), f"Score: {self.model.score}", fill="orange", font_size=28, anchor="mm")
        draw.text((180, 140), "Druk op R om opnieuw te spelen", fill="white", font_size=18, anchor="mm")
        self.texture = arcade.Texture(image)