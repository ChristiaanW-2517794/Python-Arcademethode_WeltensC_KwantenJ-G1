import arcade

BREEDTE = 600
HOOGTE = 400
SNELHEID = 200  # pixels per seconde


class TestSpel(arcade.Window):
    def __init__(self):
        super().__init__(BREEDTE, HOOGTE, "Test: bal")
        self.x = BREEDTE / 2
        self.y = HOOGTE / 2
        self.toetsen = set()  # toetsen die nu ingedrukt zijn

    def on_draw(self):
        self.clear()
        arcade.draw_circle_filled(self.x, self.y, 25, arcade.color.YELLOW)

    def on_update(self, delta_time):
        stap = SNELHEID * delta_time
        if arcade.key.LEFT in self.toetsen:
            self.x -= stap
        if arcade.key.RIGHT in self.toetsen:
            self.x += stap
        if arcade.key.UP in self.toetsen:
            self.y += stap
        if arcade.key.DOWN in self.toetsen:
            self.y -= stap

    def on_key_press(self, key, modifiers):
        self.toetsen.add(key)

    def on_key_release(self, key, modifiers):
        self.toetsen.discard(key)


if __name__ == "__main__":
    TestSpel()
    arcade.run()

    #Testprogramma