"""
Player
"""

import game_board
import scoring

class Player:
    """
    To be assigned to every player of the game, to track individual boards and score.
    """
    def __init__(self, name):
        # name of the player
        self.name = name
        # a list of cards the player has not completed
        self.uncompleted_cards = [] # player starts with no cards
        # a list of cards the player has completed
        self.completed_cards = [] # player starts with no completed cards
        # construct the player's personal game board
        self.score = 0
        self.game_board = game_board.GameBoard()

    def place_cube(self, uncompleted_cards):
        """
        Player places a cube on the board
        """
        pass

    def record_score(self):
        """
        Player records their score
        """
        self.score = scoring.score_game(self)
