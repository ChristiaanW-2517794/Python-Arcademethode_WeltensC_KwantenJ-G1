import arcade
from PIL import Image, ImageDraw

from model_spel import Houding, PinguinModel, VoorwerpModel


# Elke tekening is 100 op 70 pixels: precies 1 vakje van de ijswand.
# In Pillow ligt (0, 0) linksboven en wordt y groter naar beneden.


class PinguinSubview(arcade.Sprite):
    model: PinguinModel

    def __init__(self, model: PinguinModel):
        super().__init__()
        self.model = model
        self.refresh()

    def refresh(self):
        image = Image.new("RGBA", (100, 70), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)

        if self.model.houding == Houding.KONT:
            self.teken_kont(draw)
        else:
            self.teken_rug(draw)

        self.texture = arcade.Texture(image)

    def teken_kont(self, draw: ImageDraw.ImageDraw):
        # De pinguïn zit rechtop en kijkt naar ons.
        # Vleugels
        draw.polygon([(32, 32), (14, 48), (32, 50)], fill="midnightblue")
        draw.polygon([(68, 32), (86, 48), (68, 50)], fill="midnightblue")
        # Lijf en buik
        draw.ellipse((28, 20, 72, 66), fill="midnightblue")
        draw.ellipse((35, 30, 65, 65), fill="white")
        # Poten
        draw.ellipse((26, 58, 46, 69), fill="orange")
        draw.ellipse((54, 58, 74, 69), fill="orange")
        # Hoofd met wit gezicht
        draw.circle((50, 18), 17, fill="midnightblue")
        draw.ellipse((39, 10, 61, 32), fill="white")
        # Ogen en snavel
        draw.circle((45, 17), 2, fill="black")
        draw.circle((55, 17), 2, fill="black")
        draw.polygon([(45, 21), (55, 21), (50, 28)], fill="orange")

    def teken_rug(self, draw: ImageDraw.ImageDraw):
        # De pinguïn ligt op zijn rug: buik en poten naar boven.
        # Poten
        draw.ellipse((76, 16, 86, 38), fill="orange")
        draw.ellipse((86, 20, 96, 42), fill="orange")
        # Lijf en buik
        draw.ellipse((24, 26, 94, 66), fill="midnightblue")
        draw.ellipse((34, 26, 88, 50), fill="white")
        # Vleugel
        draw.polygon([(46, 44), (72, 48), (56, 60)], fill="royalblue")
        # Hoofd met wit gezicht
        draw.circle((21, 42), 17, fill="midnightblue")
        draw.ellipse((10, 27, 32, 47), fill="white")
        # Oog en snavel
        draw.circle((23, 36), 2, fill="black")
        draw.polygon([(12, 30), (20, 28), (13, 18)], fill="orange")


class VisjeSubview(arcade.Sprite):
    model: VoorwerpModel

    def __init__(self, model: VoorwerpModel):
        super().__init__()
        self.model = model
        self.refresh()

    def refresh(self):
        image = Image.new("RGBA", (100, 70), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)

        # Staart en rugvin
        draw.polygon([(64, 35), (86, 18), (86, 52)], fill="orangered")
        draw.polygon([(36, 22), (58, 22), (54, 10)], fill="orangered")
        # Lijf
        draw.ellipse((16, 18, 72, 52), fill="orange")
        # Zijvin
        draw.polygon([(44, 36), (58, 30), (58, 44)], fill="orangered")
        # Oog
        draw.circle((29, 31), 5, fill="white")
        draw.circle((28, 31), 2, fill="black")

        self.texture = arcade.Texture(image)


class IjsblokSubview(arcade.Sprite):
    model: VoorwerpModel

    def __init__(self, model: VoorwerpModel):
        super().__init__()
        self.model = model
        self.refresh()

    def refresh(self):
        image = Image.new("RGBA", (100, 70), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)

        # Hele ijsberg
        draw.polygon([(6, 66), (20, 34), (32, 28), (48, 4), (64, 22),
                      (78, 32), (94, 66)], fill="deepskyblue")
        # Schaduwkant rechts
        draw.polygon([(48, 4), (64, 22), (78, 32), (94, 66), (58, 66),
                      (62, 40)], fill="steelblue")
        # Sneeuw op de top
        draw.polygon([(48, 4), (64, 22), (56, 30), (48, 22), (40, 30),
                      (34, 25)], fill="white")

        self.texture = arcade.Texture(image)
