import arcade

from model_spel import SpelModel
from view_spel import PinguinView


class GameController(arcade.Window):
    my_model: SpelModel
    my_view: PinguinView

    def __init__(self, model: SpelModel, view: PinguinView):
        super().__init__(500, 700, "Pinguïnspel")
        self.my_model = model
        self.my_view = view

    def on_draw(self):
        self.clear()
        self.my_view.draw()

    def on_update(self, delta_time: float):
        self.my_model.volgende_stap(delta_time)
        self.my_view.refresh()

    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.LEFT:
            self.my_model.pinguin.stuur(-1)
        elif symbol == arcade.key.RIGHT:
            self.my_model.pinguin.stuur(1)
        elif symbol == arcade.key.DOWN:
            self.my_model.pinguin.wissel_houding()
        elif symbol == arcade.key.ENTER:
            self.my_model.start()
        elif symbol == arcade.key.R:
            self.my_model.reset()

    def on_key_release(self, symbol: int, modifiers: int):
        if symbol == arcade.key.LEFT and self.my_model.pinguin.richting == -1:
            self.my_model.pinguin.stuur(0)
        elif symbol == arcade.key.RIGHT and self.my_model.pinguin.richting == 1:
            self.my_model.pinguin.stuur(0)