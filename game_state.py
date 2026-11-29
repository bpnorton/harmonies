"""
The Game State
"""

import terrain_token
import random
import scoring
from animal_card import AnimalCard
from animal import Animal
from terrain_configuration import TerrainConfiguration, TerrainPattern
from player import Player
import json
from game_window import GameWindow
from start_window import StartWindow
import arcade

START_WIDTH = 800
START_HEIGHT = 600
GAME_WIDTH = 1440
GAME_HEIGHT = 900
TITLE = "Harmonies"

# Game Loop

class GameLoop:
    def __init__(self, players):
        # a player object
        self.players = []
        for player in players:
            self.players.append(Player(player))
        # the bag of tokens
        self.tokens = [] # empty until function is called
        self.deck = [] # empty until function called
        # the num of available spaces on the board
        self.board_spaces = 23 # the board has 23 spaces
        # the list which holds the points of everything a player has
        self.score_lst = []

    # fill tokens list with number of tokens allowed in game
    def fill_bag(self, tokens):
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

    # add tokens to pentagon board thing
    def fill_pentagon(self, tokens):
        random.shuffle(tokens)
        token_pile = []
        five_token_piles = []

        for _ in range(0, 5):
            for _ in range(0, 3):
                token_pile.append(tokens.pop())
            five_token_piles.append(token_pile)

        # refill token spots after they are taken!!

        return five_token_piles
        

    # fill deck with cards allowed in game
    def fill_deck(self, deck):
        
        with open("animal.json", "r") as f:
            data = json.load(f)

            for animal in data["animals"]:
                point_values = animal["point_values"]
                name = animal["name"]
                pattern = animal["pattern"]
                required_tokens = animal["required_tokens"]
                sprite_img = animal["sprite_img"]
                terrain_config = TerrainConfiguration(pattern, required_tokens)
                built_animal = Animal(name, sprite_img, terrain_config)
                animal_card = AnimalCard(built_animal, tuple(point_values), terrain_config)
                deck.append(animal_card)
            random.shuffle(deck)

    def fill_shop(self, deck):
        shop = []
        while len(shop) < 5:
            shop.pop(deck)
        return shop

    # uses current player and goes through steps of a turn
    def current_turn(self, player):
        pass

    # changing from one player to another
    def change_turn(self, player):
        pass

    # called at end of game to sum up totals
    def score_points(self, score_lst):
        scoring.score_game()

    # what happens when no tokens are left or no spaces on the board are left
    def end_game(self, tokens, board_spaces):
        pass

if __name__ == "__main__":
    #TODO: Finish implementing menu screen to get player names
    # start_window = StartWindow(START_WIDTH, START_HEIGHT, TITLE)
    # arcade.run()
    players = ["Tristan", "Charlie", "Ben"]
    # Start game
    game = GameLoop(players)
