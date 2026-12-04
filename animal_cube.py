"""
Animal Cube
"""

class AnimalCube:

    def __init__(self, animal):
        self.hex = None
        self.animal = animal

    def is_placed(self):
        return self.hex is not None