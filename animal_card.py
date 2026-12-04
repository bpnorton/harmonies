"""
Animal Card
"""

import animal_cube

class AnimalCard:

    def __init__(self, animal, point_values, image):
        self.point_values = point_values  # Tuple of integer point values, e.g. (5, 11)
        self.animal = animal # An Animal object
        self.animal_cubes = []
        self.image = image
        for _ in self.point_values:
            self.animal_cubes.append(animal_cube.AnimalCube(self.animal))

    
