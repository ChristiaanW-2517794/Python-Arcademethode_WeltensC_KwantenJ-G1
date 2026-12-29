import random

import arcade

from model_spel import SpelModel, Soort, VoorwerpModel
from subview_spel import (AchtergrondSubview, HellingSubview, PinguinSubview, VisjeSubview,
                          IjsblokSubview, HartjeSubview, InfoSubview, EindeSubview, VlokSubview,
                          StartSubview)


class PinguinView:
    MIDDEN = 250

    model: SpelModel
    achtergrond: AchtergrondSubview
    sprites: arcade.SpriteList

    def __init__(self, model: SpelModel):
        self.model = model
        self.achtergrond = AchtergrondSubview()
        self.achtergrond.center_x = self.MIDDEN
        self.achtergrond.center_y = 350
        self.sprites = arcade.SpriteList()
        self.refresh()

    def refresh(self):
        # Van ver naar dichtbij: wat laatst komt, ligt bovenop.
        self.sprites.clear()
        self.sprites.append(self.achtergrond)
        self.plaats_helling()
        for voorwerp in self.model.voorwerpen:
            if voorwerp.afstand > 0:
                self.plaats_voorwerp(voorwerp)
        self.plaats_pinguin()
        for voorwerp in self.model.voorwerpen:
            if voorwerp.afstand <= 0:
                self.plaats_voorwerp(voorwerp)
        if self.model.moet_schudden():
            self.schud()
        self.plaats_vlokken()
        self.plaats_info()
        if not self.model.gestart:
            self.plaats_start()
        elif self.model.is_afgelopen():
            self.plaats_einde()

    def schud(self):
        opzij = random.randint(-8, 8)
        omhoog = random.randint(-8, 8)
        for sprite in self.sprites:
            if sprite != self.achtergrond:
                sprite.center_x += opzij
                sprite.center_y += omhoog

    def plaats_helling(self):
        subview = HellingSubview(self.model.pinguin)
        subview.center_x = self.MIDDEN
        subview.center_y = 234
        self.sprites.append(subview)

    def plaats_voorwerp(self, voorwerp: VoorwerpModel):
        if voorwerp.soort == Soort.VISJE:
            subview = VisjeSubview(voorwerp)
        elif voorwerp.soort == Soort.HARTJE:
            subview = HartjeSubview(voorwerp)
        else:
            subview = IjsblokSubview(voorwerp)
        opzij = voorwerp.x - self.model.pinguin.x
        subview.center_x = self.MIDDEN + opzij * 114 * subview.factor
        onderkant = 531 - 511 * subview.factor
        subview.center_y = onderkant + subview.height / 2
        self.sprites.append(subview)

    def plaats_pinguin(self):
        subview = PinguinSubview(self.model.pinguin)
        subview.center_x = self.MIDDEN
        subview.center_y = 70
        self.sprites.append(subview)

    def plaats_vlokken(self):
        for vlok in self.model.vlokken:
            subview = VlokSubview(vlok)
            subview.center_x = vlok.x * 5
            subview.center_y = vlok.y * 7
            self.sprites.append(subview)

    def plaats_info(self):
        subview = InfoSubview(self.model)
        subview.center_x = self.MIDDEN
        subview.center_y = 675
        self.sprites.append(subview)

    def plaats_start(self):
        subview = StartSubview()
        subview.center_x = self.MIDDEN
        subview.center_y = 380
        self.sprites.append(subview)

    def plaats_einde(self):
        subview = EindeSubview(self.model)
        subview.center_x = self.MIDDEN
        subview.center_y = 380
        self.sprites.append(subview)

    def draw(self):
        self.sprites.draw()
