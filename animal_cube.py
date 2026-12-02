"""
Animal Cube
"""

import animal
import animal_card
from hex import Hex

class AnimalCube:

    def __init__(self):
        self.Hex = None

    def is_placed(self):
        return self.Hex is not None