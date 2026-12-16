"""
AI Player
"""

import random

class AIPlayer():
    """
    AI Player which can optionally be added to the game
    It is not very smart but they are trying their best
    """

    def __init__(self, game_loop):
        self.game_loop = game_loop
        self.turns_taken = 0

    def take_turn(self):
        """
        AI makes all the possible moves of their turn
        """
        self.pick_card()
        self.pick_tokens()
        self.place_tokens()
        self.place_cubes()
        self.turns_taken += 1

    def pick_card(self):
        """
        AI randomly picks a card
        """
        gl = self.game_loop
        options = [i for i, c in enumerate(gl.card_shop) if c is not None]
        if options and self.turns_taken % 2 == 0:
            gl.take_card(random.choice(options))

    def pick_tokens(self):
        """
        AI randomly takes tokens
        """
        gl = self.game_loop
        piles = [p for p in gl.token_shop if len(p) > 0]
        if piles:
            gl.take_tokens(random.choice(piles))

    def place_tokens(self):
        """
        AI randomly places tokens on the board
        """
        gl = self.game_loop
        board = gl.current_player.game_board
        for token in list(gl.tokens_taken):
            hexes = board.hexes[:]
            random.shuffle(hexes)
            for target in hexes:
                if target.add_token(token):
                    break
            gl.tokens_taken.remove(token)

    def place_cubes(self):
        """
        AI places cubes, if possible, on the board
        """
        player = self.game_loop.current_player
        for card in list(player.uncompleted_cards):
            for target in player.game_board.hexes:
                if player.place_cube(card, target):
                    break
