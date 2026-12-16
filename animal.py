"""
Animal
"""

class Animal: # pylint: disable=too-few-public-methods
    """
    Animal which is essentially a dataclass held by an Animal Card
    """
    def __init__(self, name, sprite_img, terrain_config):
        self.name = name # A string, e.g. "Grizzly Bear"
        self.sprite_img = sprite_img # A string, e.g. "./Sprites/Bear.png"
        self.terrain_config = terrain_config # Terrain configuration for valid habitat
