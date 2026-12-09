"""
Animal Cube
"""

import arcade
import constants

class AnimalCube(arcade.Sprite):

    def __init__(self, animal):

        super().__init__(animal.sprite_img, constants.ANIMAL_SCALE)
        self.animal = animal
        self.hex = None

    def is_placed(self):
        return self.hex is not None