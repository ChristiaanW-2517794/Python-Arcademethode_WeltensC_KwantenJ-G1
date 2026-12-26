import arcade

from model_spel import SpelModel
from view_spel import PinguinView
from controller_spel import GameController


if __name__ == '__main__':
    model = SpelModel()
    view = PinguinView(model)
    controller = GameController(model, view)
    arcade.run()