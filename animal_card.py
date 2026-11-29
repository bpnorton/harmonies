"""
Animal Card
"""

import animal
import animal_cube
from terrain_token import TerrainType

color_info = {
    TerrainType.WATER: (133,175,227,100),
    TerrainType.GRASS: (237,233,113,100),
    TerrainType.STONE: (152,150,156,100),
    TerrainType.WOOD: (158,112,69,100),
    TerrainType.LEAVES: (160,218,138,100),
    TerrainType.BRICK: (201,70,65,100)
}

class AnimalCard:

    def __init__(self, animal, point_values, terrain_config):
        self.point_values = point_values  # Tuple of integer point values, e.g. (5, 11)
        self.animal = animal # An Animal object
        self.animal_cubes = []
        self.terrain_config = terrain_config
        self.color = color_info[terrain_config.required_tokens[0][-1]]
        for val in self.point_values:
            self.animal_cubes.append(AnimalCube(self.animal))

    
