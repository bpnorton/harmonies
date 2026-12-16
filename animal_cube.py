"""
Animal Cube
"""

import arcade
import constants

class AnimalCube(arcade.Sprite):
    """
    Animal cubes contained by the cards, for the player to place on terrain tokens
    """
    def __init__(self, animal):

        super().__init__(animal.sprite_img, constants.ANIMAL_SCALE)
        self.animal = animal
        self.hex = None

    def is_placed(self):
        """
        Check if cube has already been placed
        """
        return self.hex is not None
