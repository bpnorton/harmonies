"""
The Game State
"""

import json
import random
import terrain_token
import scoring
from animal_card import AnimalCard
from animal import Animal
from terrain_configuration import TerrainConfiguration, TerrainPattern


class GameLoop:
    """
    For the functionality of keeping track of turns, passing them, and making moves.
    """
    def __init__(self, players):
        # a player object
        self.player = players
        # the bag of tokens
        self.tokens = [] # empty until function is called
        self.deck = [] # empty until function called
        # the num of available spaces on the board
        self.board_spaces = 23 # the board has 23 spaces
        # the list which holds the points of everything a player has
        self.score_lst = []

    # fill tokens list with number of tokens allowed in game
    def fill_bag(self, tokens):
        """
        Add all of the tokens to the game's 'token bag'
        """
        # water tokens
        for _ in range(0, 23):
            tokens.append(terrain_token.TerrainToken(0))

        # grass/fields tokens
        for _ in range(0, 19):
            tokens.append(terrain_token.TerrainToken(1))

        # stone tokens
        for _ in range(0, 23):
            tokens.append(terrain_token.TerrainToken(2))

        # wood tokens
        for _ in range(0, 21):
            tokens.append(terrain_token.TerrainToken(3))

        # leaves tokens
        for _ in range(0, 19):
            tokens.append(terrain_token.TerrainToken(4))

        # brick tokens
        for _ in range(0, 15):
            tokens.append(terrain_token.TerrainToken(5))

    def fill_pentagon(self, tokens):
        """
        Add tokens to the pentagon for the players to grab from.
        """
        random.shuffle(tokens)
        token_pile = []
        five_token_piles = []

        for _ in range(0, 5):
            for _ in range(0, 3):
                token_pile.append(tokens.pop())
            five_token_piles.append(token_pile)

        # refill token spots after they are taken!!
        return five_token_piles

    def fill_deck(self, deck):
        """
        Load all of the animal cards into the game.
        """
        with open("animal.json", "r", encoding="utf-8") as f:
            data = json.load(f)

            for animal in data["animals"]:
                point_values = animal["point_values"]
                name = animal["name"]
                pattern = animal["pattern"]
                required_tokens = animal["required_tokens"]
                sprite_img = animal["sprite_img"]
                terrain_config = TerrainConfiguration(pattern, required_tokens)
                built_animal = Animal(name, sprite_img, terrain_config)
                animal_card = AnimalCard(built_animal, tuple(point_values))
                deck.append(animal_card)
                random.shuffle(deck)

    def fill_shop(self, deck):
        """
        # TODO: Need clarification on this one.
        """
        shop = []
        while len(shop) < 5:
            shop.pop(deck)
        return shop

    def current_turn(self, player):
        """
        Keeps track of the steps of the current player turn.
        """
        pass

    def change_turn(self, player):
        """
        Pass the turn from one player to another.
        """
        pass

    def score_points(self, score_lst):
        """
        Declare the victor at the end of the game ?
        """
        scoring.score_game()

    def end_game(self, tokens, board_spaces):
        """
        Declare the game finished, once there are no tokens, or a player
        has no open board spaces remaining.
        """
        pass
