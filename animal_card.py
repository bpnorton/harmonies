"""
Animal Card
"""
import arcade
import animal_cube
import constants

class AnimalCard(arcade.Sprite):
    """
    Animal cards which the players can hold in their hand to score with
    """

    def __init__(self, animal, point_values, image):
        super().__init__(image)
        self.scale = min(constants.CARD_WIDTH / self.texture.width,
                         constants.CARD_HEIGHT / self.texture.height)
        self.point_values = point_values  # Tuple of integer point values, e.g. (5, 11)
        self.animal = animal # An Animal object
        self.animal_cubes = []
        self.image = image
        for _ in self.point_values:
            self.animal_cubes.append(animal_cube.AnimalCube(self.animal))
