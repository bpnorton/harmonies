"""
The Game State
"""

import json
import random
import terrain_token
import arcade
import constants
import scoring
from player import Player
from animal_card import AnimalCard
from animal import Animal
from terrain_configuration import TerrainConfiguration


class GameLoop:
    """
    For the functionality of keeping track of turns, passing them, and making moves.
    """
    def __init__(self, players):
        # a player object
        self.players = []
        for string in players:
            self.players.append(Player(string))
        random.shuffle(self.players)
        # current turn value
        self.turn_index = 0
        self.current_player = self.players[0]  # player 1 starts the game
        # Initialize bag of tokens
        self.token_bag = []
        self.fill_bag()
        # Initialize token shop
        self.token_shop = [arcade.SpriteList(), arcade.SpriteList(),
                           arcade.SpriteList(), arcade.SpriteList(),
                           arcade.SpriteList()]
        self.fill_pentagon()
        # Set up empty player token slots
        self.tokens_taken = arcade.SpriteList()
        # Initialize deck
        self.deck = []
        # TODO: return this to fill_deck after testing, this is ONLY for testing with the penguin card!!
        # self.fill_deck()
        self.fill_deck_penguins()
        # Initialize card shop
        self.card_shop = []
        self.fill_card_shop()
        # Turn and game booleans
        # if the game is over or not
        self.tokens_taken_this_turn = False
        self.card_taken_this_turn = False

        self.game_over = False

    # fill tokens list with number of tokens allowed in game
    def fill_bag(self):
        """
        Add all of the tokens to the game's 'token bag'
        """
        # water tokens
        for _ in range(0, 23):
            self.token_bag.append(terrain_token.TerrainToken(0))

        # grass/fields tokens
        for _ in range(0, 19):
            self.token_bag.append(terrain_token.TerrainToken(1))

        # stone tokens
        for _ in range(0, 23):
            self.token_bag.append(terrain_token.TerrainToken(2))

        # wood tokens
        for _ in range(0, 21):
            self.token_bag.append(terrain_token.TerrainToken(3))

        # leaves tokens
        for _ in range(0, 19):
            self.token_bag.append(terrain_token.TerrainToken(4))

        # brick tokens
        for _ in range(0, 15):
            self.token_bag.append(terrain_token.TerrainToken(5))

        random.shuffle(self.token_bag)

    def fill_pentagon(self):
        """
        Add tokens to the pentagon for the players to grab from.
        """
        coords = ((822, 633), (983, 751), (1148, 633), (1093, 440), (877, 440))
        for i in range(len(self.token_shop)):
            spot = self.token_shop[i]
            while len(spot) < 3 and len(self.token_bag) >= 3:
                token1 = self.token_bag.pop()
                token2 = self.token_bag.pop()
                token3 = self.token_bag.pop()
                token1.center_x = coords[i][0]
                token1.center_y = coords[i][1] + 25
                spot.append(token1)
                token2.center_x = coords[i][0] - 30
                token2.center_y = coords[i][1] - 18
                spot.append(token2)
                token3.center_x = coords[i][0] + 30
                token3.center_y = coords[i][1] - 18
                spot.append(token3)

    def fill_deck(self):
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
                # sprite_img = animal["sprite_img"]
                # replace BearCard.png with card_img when we have them ready
               # card_img = animal["card_img"]
                terrain_config = TerrainConfiguration(pattern, required_tokens)
                built_animal = Animal(name, "Sprites/Penguin.png", terrain_config)
                # TODO: penguin card is temporary and example case!
                # add code to change animals depending on card
                animal_card = AnimalCard(built_animal, tuple(point_values), "Sprites/PenguinCard.png")
                self.deck.append(animal_card)
                random.shuffle(self.deck)

    # TODO: This is only a testing function!!! Delete when we are done with it.
    def fill_deck_penguins(self):
        terrain_config = TerrainConfiguration("HAT", [[2], [0], [0]])
        built_animal = Animal("Penguin", "Sprites/Penguin.png", terrain_config)
        for i in range(20):
            animal_card = AnimalCard(built_animal, (4, 10, 16), "Sprites/PenguinCard.png")
            self.deck.append(animal_card)

    def fill_card_shop(self):
        """
        load cards from the deck into the pool of 5 on display
        """
        while len(self.card_shop) < 5:
            self.card_shop.append(None)
        for i, card in enumerate(self.card_shop):
            if card is None and self.deck:
                self.card_shop[i] = self.deck.pop()

    """
    FUNCTIONS FOR PLAYERS TO MODIFY GAME STATE

    """
    
    def take_card(self, index):
        """
        Player takes a card from the deck
        return: Whether card was taken
        """
        card = self.card_shop[index]
        hand = self.current_player.uncompleted_cards
        if card is None or self.card_taken_this_turn or len(hand) >= constants.MAX_CARDS:
            return False
        hand.append(card)
        # refill shop
        self.card_shop[index] = None
        self.card_taken_this_turn = True  
        return True
    

    # player takes tokens from the pile
    def take_tokens(self, pile):
        """
        Player grabs tokens from the token wheel
        return: Tokens that the player takes
        """
        coords = (855, 980, 1105)
        for x in coords:
            token = pile.pop()
            token.scale = constants.TOKEN_SCALE
            token.center_x = x
            token.center_y = 300
            self.tokens_taken.append(token)
        self.tokens_taken_this_turn = True

    def end_turn(self):
        """
        Passes turn to the next player.
        """
        if not self.tokens_taken_this_turn or len(self.tokens_taken) > 0:
            return False
        self.turn_index = (self.turn_index + 1) % len(self.players)
        self.current_player = self.players[self.turn_index]
        self.tokens_taken_this_turn = False
        self.card_taken_this_turn = False
        self.fill_pentagon() 
        self.fill_card_shop()
        return True

    def current_turn(self, players):
        """
        Keeps track of the steps of the current player turn.
        """
        while not self.game_over:
            current_player = self.current_player[turn_num % len(players)]

            # run player functions for actions
            self.current_player.take_card(self, current_player, self.current_player.deck)
            self.current_player.grab_tokens(self, self.current_player.tokens)
            current_player.place_cube(current_player.uncompleted_cards)
            current_player.record_score(self.current_player.score_lst)

            turn_num += 1

    def score_points(self):
        """
        Record a player's current score
        """
        scoring.score_game(self.current_player)


    def end_game(self):
        """
        Declare the game finished, once there are no tokens, or a player
        has no open board spaces remaining.
        """
        end = False
        if len(self.token_bag) > 3:
            end = True
        for target_hex in self.current_player.game_board.hexes:
            if target_hex.tokens == []:
                break
            else:
                end = True
        return end