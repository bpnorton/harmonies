"""
Game board node (represents a hexagonal piece of the game board)

"""
class Hex:
    """
    Represents one hexagonal spot on the board
    """

    def __init__(self, name, coordinates):
        self.name = name
        self.tokens = [] # The board is empty at the start of the game
        self.animal_cube = None # No animals yet!
        self.neighbors = [None for i in range(6)]
        self.coordinates = coordinates # A 2-tuple of ints describing where on the board it is

    def add_token(self, token):
        """
        :param token: The player is trying to place a token on the hex
        :return: Whether the token placement was successful
        """
        if self.animal_cube is not None:
            return False
        if not self.tokens:
            below = -1
        else:
            below = self.tokens[-1].type
        if token.is_placeable(len(self.tokens), below):
            self.tokens.append(token)
            return True
        return False

    def remove_token(self, placed_this_turn):
        """
        :param placed_this_turn: The game state class should keep
        track of the hexes where tokens were placed this turn
        :return: The removed token, if valid
        """
        if self.animal_cube is None and placed_this_turn is True:
            return self.tokens.pop(-1)
        return None

    def can_add_animal(self, animal_cube):
        """
        Validate terrain configuration test upon placement of a cube
        """
        return (self.animal_cube is None
                and animal_cube.animal.terrain_config.validate(self))

    def add_animal(self, animal_cube):
        """
        :param animal_cube: The animal cube placed
        :return: Whether the placement is successful
        """
        if self.can_add_animal(animal_cube):
            self.animal_cube = animal_cube
            animal_cube.hex = self
            return True
        return False

    def add_neighbor(self, neighbor, direction):
        """
        :param neighbor: The neighboring hex
        :param direction: An integer in range(6), encoding the
        direction of that hex (West = 0, increasing clockwise)
        """
        self.neighbors[direction] = neighbor

    def __repr__(self):
        string = self.name
        if not self.tokens:
            return "Hex " + string + " is empty"
        string += ":"
        for token in self.tokens:
            string += " " + str(token.type.name)
        return "Hex " + string
