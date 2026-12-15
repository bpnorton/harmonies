"""
AI Player
"""

import arcade
import constants
import game_board
import game_state
import random
from player import Player

class AIPlayer(arcade.Sprite):

    def __init__(self, name):
        # reference GameLoop
        self.game_loop = game_state.GameLoop(self)

        # define ai player
        self.ai_player = self.game_loop.players[name]

    def set_ai_player(self):
        set_ai_player = input("Enter AI player name: ")
        if set_ai_player in self.game_loop.players:
            self.ai_player = set_ai_player
        else:
            print("Player name not found.")
            set_ai_player = input("Enter AI player name: ")

    def ai_take_card(self):
        """
        AI takes a random card from deck and deletes it
        """
        # call fill shop
        self.game_loop.fill_card_shop()

        # ask ai to pick a card
        ai_pick = int(random.randint(0, 4))
        card = self.game_loop.card_shop[ai_pick]

        # remove card from shop
        self.game_loop.card_shop.pop(card)

        # refill shop
        self.game_loop.fill_card_shop()

    def grab_tokens(self):
        """
        AI grabs random token from wheel and deletes it
        """
        # call fill pentagon
        self.game_loop.fill_pentagon()

        # ask ai to pick token pile
        ai_pick = int(random.randint(0, 4))
        token = self.game_loop.token_shop[ai_pick]

        # remove token from shop
        self.game_loop.token_shop.remove(token)

        # refill pentagon
        self.game_loop.fill_pentagon()