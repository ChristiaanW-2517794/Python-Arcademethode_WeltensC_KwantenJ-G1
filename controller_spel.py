import arcade

from model_spel import PinguinModel
from view_spel import PinguinView


class GameController(arcade.Window):
    my_model: PinguinModel
    my_view: PinguinView

    def __init__(self, model: PinguinModel, view: PinguinView):
        super().__init__(500, 700, "Pinguïnspel", pixel_perfect=True)
        self.my_model = model
        self.my_view = view

    def on_draw(self):
        self.clear()
        self.my_view.draw()

    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.LEFT:
            self.my_model.ga_links()
        elif symbol == arcade.key.RIGHT:
            self.my_model.ga_rechts()
        elif symbol == arcade.key.SPACE:
            self.my_model.wissel_houding()
        # Aanzetten zodra het model een methode opnieuw() heeft:
        # elif symbol == arcade.key.R:
        #     self.my_model.opnieuw()
        self.my_view.refresh()
