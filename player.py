"""
Player
"""

import game_board

# I'm disabling too-few-public-methods because
# this is essentially a dataclass and we don't need another method.
class Player: # pylint: disable=too-few-public-methods
    """
    To be assigned to every player of the game, to track individual boards and score.
    """
    def __init__(self, name):
        # name of the player
        self.name = name
        # if AI player
        self.is_ai = name.strip().startswith("BOT")
        # a list of cards the player has not completed
        self.uncompleted_cards = [] # player starts with no cards
        # a list of cards the player has completed
        self.completed_cards = [] # player starts with no completed cards
        # construct the player's personal game board
        self.score = 0
        self.game_board = game_board.GameBoard()

    def place_cube(self, card, target_hex):
        """
        Player places a cube on the board
        """
        if card not in self.uncompleted_cards:
            return False
        if not target_hex.add_animal(card.animal_cubes[-1]):
            return False
        card.animal_cubes.pop()
        if not card.animal_cubes:
            self.uncompleted_cards.remove(card)
            self.completed_cards.append(card)
        return True
