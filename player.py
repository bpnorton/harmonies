"""
Player
"""

import random
import game_board

class Player:
    """
    To be assigned to every player of the game, to track individual boards and score.
    """
    def __init__(self, name, deck, tokens, game_state):
        # name of the player
        self.name = name
        # give the player access to the universal game state
        self.game_state = game_state
        # the list of cards in the deck (from game_state)
        self.deck = self.game_state.fill_deck(deck)
        # a list of tokens the player has
        self.tokens = [] # player starts with zero tokens
        # a list of cards the player has not completed
        self.uncompleted_cards = [] # player starts with no cards
        # a list of cards the player has completed
        self.completed_cards = [] # player starts with no completed cards
        # construct the player's personal game board
        self.game_board = game_board.GameBoard()

    # player takes a card from the deck
    def take_card(self):
        """
        Player takes a card from the deck
        return: The card that the player adds to their deck
        """
        card = self.game_state.fill_shop(random.randint(0, 4))
        self.uncompleted_cards.append(card)
        return card

    def grab_tokens(self):
        """
        Player grabs tokens from the token wheel
        return: Tokens that the player takes
        """
        token = self.game_state.fill_pentagon(random.randint(0, 4))
        self.tokens.append(token)
        return token

    def place_cube(self, uncompleted_cards):
        """
        Player places a cube on the board
        """
        pass

    def record_score(self, completed_cards):
        """
        Player records their score
        """
        pass
