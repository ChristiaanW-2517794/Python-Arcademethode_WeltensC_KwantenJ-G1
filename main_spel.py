import arcade
from model_spel import PinguinModel
from view_spel import PinguinView
from controller_spel import GameController
#We importeren hier alles samen en voeren het programma uit:
#De subview ontbreekt, dit vullen we later in

if __name__ == '__main__':
    model = PinguinModel()
    view = PinguinView(model)
    controller = GameController(model, view)
    arcade.run()
#Hier declareren we de code die we gaan runnen.