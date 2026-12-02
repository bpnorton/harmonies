"""
The Game State
"""

import json
import random
import terrain_token
import scoring
import player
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
        self.token_bag = [] # empty until function is called
        self.token_shop = [[],[],[],[],[]]
        self.deck = [] # empty until function called
        # the num of available spaces on the board
        self.board_spaces = 23 # the board has 23 spaces
        # the current round of the game
        self.turns = 0
        # if the game is over or not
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
        for pile in self.token_shop:
            while len(pile) < 3:
                pile.append(self.token_bag.pop())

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
        load cards from the deck into the pool of 5 on display
        """
        shop = []
        while len(shop) <= 5:
            shop = deck.pop()
        return shop

    """
    FUCTIONS FOR PLAYERS TO MODIFY GAME STATE

    """

    # set up the number of players playing the game
    def setup_players(self, num_players):
        """
        Set up the number of players playing the game.
        """
        player_list = []

        for plynum in range(num_players):
            name = input(f"Enter the name of player {plynum + 1}: ")
            single_player = player.Player(name)
            player_list.append(single_player)

        return player_list
    
    # player takes a card from the deck
    def take_card(self, player, deck, fill_shop):
        """
        Player takes a card from the deck
        return: The card that the player adds to their deck
        """
        # call fill shop
        fill_shop(self, deck)

        # ask player to pick a card
        user_pick = int(input("Pick a card from the shop (0-4): "))
        card = fill_shop.pop(user_pick)

        # append picked card to players hand
        player.uncompleted_cards.append(card)

        # refill shop
        fill_shop()

        return card

    # player takes tokens from the pile
    def grab_tokens(self):
        """
        Player grabs tokens from the token wheel
        return: Tokens that the player takes
        """
        fill_pentagon(self, tokens)
        user_pick = int(input("Pick one group of tokens from the pentagon (0-4): "))
        token = fill_pentagon.pop(user_pick)

        fill_pentagon(self, tokens)
        return token

    def current_turn(self, player, deck, tokens, take_card, grab_tokens, turn_num, game_over):
        """
        Keeps track of the steps of the current player turn.
        """
        while not game_over:
            current_player = player[turn_num % len(player)]

            # run player functions for actions
            take_card(self, current_player, deck)
            grab_tokens(self, tokens)
            current_player.place_cube(current_player.uncompleted_cards)
            current_player.record_score(self.score_lst)

            turn_num += 1

    def score_points(self, player):
        """
        Record a player's current score
        """
        player.record_score()
        

    def end_game(self, player):
        """
        Declare the game finished, once there are no tokens, or a player
        has no open board spaces remaining.
        """
        end = False
        if len(self.token_bag) > 3:
            end = True
        for target_hex in player.game_board.hexes:
            if target_hex.tokens == []:
                break
            else:
                end = True
        return end