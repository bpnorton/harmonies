"""
Here lives the GUI!

oh boy here we go...
"""

import math
import arcade
import ai_player
import game_state
import constants
import scoring

class GameWindow(arcade.Window):
    """
    Main window containing game board and cards
    """

    def __init__(self, width, height, title, game_loop):

        super().__init__(width, height, title)
        arcade.set_background_color(constants.BACKGROUND_COLOR)
        self.game_loop = game_loop
        self.setup()

    def setup(self):
        """
        Creates data structures and draws elements of game board to begin with
        """
        # Initialize static elements
        self.add_card_shadows()
        self.add_token_shadow()
        self.ai = ai_player.AIPlayer(self.game_loop)
        self.game_board = self.game_loop.current_player.game_board
        self.board_hexes = None
        self.make_board_hexes()


        # Initialize sprites
        self.clickable_sprites = arcade.SpriteList()
        self.holding = arcade.SpriteList()
        self.base_sprites = arcade.SpriteList()

        self.token_shop = arcade.Sprite("Sprites/TokenShop.png", constants.SHOP_SCALE)
        self.token_shop.center_x = 950
        self.token_shop.center_y = 600
        self.base_sprites.append(self.token_shop)

        self.fill_board()

    # Game loop stuff
        self.players = self.game_loop.players
        self.placed_this_turn = []
        self.prev_x = 0
        self.prev_y = 0

        # Create end turn button
        texture = arcade.load_texture("Sprites/EndTurn.png").crop(658, 676, 169, 65)
        self.end_turn_button = arcade.Sprite(texture)
        self.end_turn_button.position = (900, 180)
        self.base_sprites.append(self.end_turn_button)

        # Create turn and score message
        self.turn_text = arcade.Text("", 980, 50, arcade.color.BLACK,
                                     font_name="Big Caslon", font_size=20, anchor_x="center")


        self.show_current_player()

        # Drag cards
        self.selected_card = None

        self.lay_out_cards()

        self.maybe_start_ai()

    def show_current_player(self):
        """
        Changes turn and updates the window to reflect the new player
        """
        player = self.game_loop.current_player
        self.game_board = player.game_board
        self.fill_board()
        self.lay_out_cards()
        self.update_score()

    def lay_out_cards(self):
        """
        Cards that player holds appear in the shadows on their turn
        All other cards show in the shop
        """
        self.card_list = arcade.SpriteList()
        self.card_cubes = arcade.SpriteList()

        for i, card in enumerate(self.game_loop.current_player.uncompleted_cards):
            self.size_card(card, 1)
            card.position = (106 + 180 * i, self.height - 123)
            self.card_list.append(card)
            # Show the cubes still left on the card
            for j, cube in enumerate(card.animal_cubes):
                cube.scale = 32 / cube.texture.height
                cube.position = (card.right - 10, card.top - 15 - 34 * j)
                self.card_cubes.append(cube)
        for i, card in enumerate(self.game_loop.card_shop):
            if card is not None:
                self.size_card(card, constants.SHOP_CARD_SCALE)
                # I think this all ends up lining up? I am not sure how it scales
                # to different resolution monitors but works on mine
                card.position = (1380, 800 - 188 * constants.SHOP_CARD_SCALE * i)
                self.card_list.append(card)

    def size_card(self, card, factor):
        """
        :param card:
        :param factor:
        Resizes the card to fit in either the shop or the player's hand
        """
        card.scale = factor * min(constants.CARD_WIDTH / card.texture.width,
                                  constants.CARD_HEIGHT / card.texture.height)

    def on_draw(self):
        self.clear()
        self.card_shadows.draw()
        self.token_shadow.draw()
        self.board_hexes.draw()
        self.base_sprites.draw()
        for spot in self.game_loop.token_shop:
            spot.draw()
        self.game_loop.tokens_taken.draw()
        self.stuff_on_board.draw()
        self.turn_text.draw()
        self.card_list.draw()
        self.card_cubes.draw()
        self.holding.draw()

    def on_mouse_release(self, x, y, button, modifiers):
        if self.game_loop.current_player.is_ai:
            return
        if button == arcade.MOUSE_BUTTON_LEFT:
            # End turn button
            if self.end_turn_button.collides_with_point((x, y)):
                if self.game_loop.end_turn():
                    self.placed_this_turn = []
                    self.selected_card = None
                    self.show_current_player()
                    self.maybe_start_ai()
                    self.lay_out_cards()
                return


            # Make sure that if you are holding token this attempts to place it
            if len(self.holding) != 0:
                target = self.on_hex(x, y)
                item = self.holding[0]
                if target is not None and target.add_token(item):
                    self.holding.remove(item)
                    self.game_loop.tokens_taken.remove(item)
                    self.fill_board()
                    self.update_score()
                else:
                    self.holding.remove(item)
                    item.center_x = self.prev_x
                    item.center_y = self.prev_y
                return

            # Clicking cards, either add to your hand or prepare to place cube
            cards = arcade.get_sprites_at_point((x, y), self.card_list)
            if cards:
                self.click_card(cards[-1])
                return

            # Place cube from currently selected card
            target = self.on_hex(x, y)
            if self.selected_card is not None and target is not None:
                if self.game_loop.current_player.place_cube(self.selected_card, target):
                    self.selected_card = None
                    self.fill_board()
                    self.lay_out_cards()
                    self.update_score()
                return

            # Click token to pick up
            clicked = arcade.get_sprites_at_point((x, y), self.game_loop.tokens_taken)
            if clicked:
                self.prev_x = clicked[-1].center_x
                self.prev_y = clicked[-1].center_y
                self.holding.append(clicked[-1])
                return

            # Click token pile
            if not self.game_loop.tokens_taken_this_turn:
                pile = self.on_token_shop(x, y)
                if pile != -1 and len(self.game_loop.token_shop[pile]) > 0:
                    self.game_loop.take_tokens(self.game_loop.token_shop[pile])

    def click_card(self, card):
        """
        :param card:
        Handles actions to do with animal cards, including taking a card,
        placing an animal cube from a card, and canceling an animal cube placement
        """
        if card in self.game_loop.card_shop:
            if self.game_loop.take_card(self.game_loop.card_shop.index(card)):
                self.lay_out_cards()
                self.update_score()
        elif self.selected_card is card:
            # Click again to cancel
            self.selected_card = None
        else:
            self.selected_card = card

    def on_mouse_motion(self, x, y, dx, dy):
        for sprite in self.holding:
            sprite.center_x = x
            sprite.center_y = y


    def hex_to_grid(self, coordinates):
        """
        Helper function to place hexes and determine if a hex has been clicked
        :param coordinates: A hex's official coordinates within the board
        :return: The cartesian coordinates of the hex within the game window
        """
        hex_center_offset = 70
        initial_x = 90
        initial_y = 575
        x = initial_x + 2 * hex_center_offset * coordinates[0] + hex_center_offset * coordinates[1]
        y = initial_y - hex_center_offset*coordinates[1] * constants.ROOT3

        return x,y

    def make_board_hexes(self):
        """
        Draws the 23 hexes of the board onto the game window
        """
        board_hexes = arcade.shape_list.ShapeElementList()
        # To change token dimensions, spacing, color, change these values
        color = (210, 210, 190, 255)
        color_sequence = [color, color, color]
        hex_size = 68
        # Create the shapes
        for spot in self.game_board.hexes:
            x, y = self.hex_to_grid(spot.coordinates)
            # Build a hex out of triangles
            edge_points = [(x - hex_size,y - hex_size/constants.ROOT3),
                           (x - hex_size, y + hex_size/constants.ROOT3),
                           (x, y + 2*hex_size/constants.ROOT3),
                           (x + hex_size, y + hex_size/constants.ROOT3),
                           (x + hex_size, y - hex_size/constants.ROOT3),
                           (x, y - 2*hex_size/constants.ROOT3)]
            for i in range(6):
                triangle = arcade.shape_list.create_triangles_filled_with_colors(
                    [(x, y), edge_points[i], edge_points[(i + 1)%6]], color_sequence)
                board_hexes.append(triangle)
        self.board_hexes = board_hexes

    def fill_board(self):
        """
        Creates and updates all objects on the game board, including tokens and animal cubes
        """
        stuff_on_board = arcade.SpriteList()
        spacing = 25 * constants.TOKEN_SCALE
        for spot in self.game_board.hexes:
            for i, this_token in enumerate(spot.tokens):
                this_token.center_x = self.hex_to_grid(spot.coordinates)[0]
                this_token.center_y = self.hex_to_grid(spot.coordinates)[1] + spacing * i - spacing
                stuff_on_board.append(this_token)
            if spot.animal_cube is not None:
                cube = spot.animal_cube
                cube.scale = constants.ANIMAL_SCALE
                x, y = self.hex_to_grid(spot.coordinates)
                cube.position = (x, y + spacing * len(spot.tokens) - spacing)
                stuff_on_board.append(cube)

        self.stuff_on_board = stuff_on_board

    def on_hex(self, x, y):
        """
        :param x: X-coordinate of click
        :param y: Y-coordinate of click
        :return: The clicked hex if any
        """
        for hex in self.game_board.hexes:
            hex_x, hex_y = self.hex_to_grid(hex.coordinates)
            if math.sqrt((hex_x - x)**2 + (hex_y - y)**2) < 68:
                return hex
        return None

    def on_token_shop(self, x, y):
        """
        :param x: X-coordinate of click
        :param y: Y-coordinate of click
        :return: The clicked spot of the token shop if any
        """
        coords = ((819,635),(982,751),(1150,635),(1095,440),(875,440))
        for i, pair in enumerate(coords):
            if math.sqrt((pair[0] - x)**2 + (pair[1] - y)**2) < 68:
                return i
        return -1

    def update_score(self):
        """
        Updates the message at the bottom of the window
        """
        player = self.game_loop.current_player
        player.score = scoring.score_game(player)
        self.turn_text.text = f"{player.name}'s turn. Score: {player.score} points"

    def add_card_shadows(self):
        """
        Draws the shadows behind the player's hand
        """
        card_shadows = arcade.shape_list.ShapeElementList()
        # To change card shadow dimensions, spacing, color, change these values
        color = constants.SHADOW_COLOR
        card_width = 147
        card_height = 220
        radius = 15
        spacing = 33
        # Shapes
        y = self.height - (card_height//2 + spacing - 20)
        for x in range(card_width//2 + spacing, 4*(card_width + spacing) + card_width//2,
                       card_width + spacing):
            # Rectangles
            wide_rect = arcade.shape_list.create_rectangle_filled(
                x, y, card_width, card_height - 2*radius, color)
            card_shadows.append(wide_rect)
            tall_rect = arcade.shape_list.create_rectangle_filled(
                x, y, card_width - 2*radius, card_height, color)
            card_shadows.append(tall_rect)
            # Corners
            upper_left = arcade.shape_list.create_ellipse_filled(
                x - card_width//2 + radius, y + card_height//2 - radius, 2*radius, 2*radius, color)
            card_shadows.append(upper_left)
            upper_right = arcade.shape_list.create_ellipse_filled(
                x + card_width//2 - radius, y + card_height//2 - radius, 2*radius, 2*radius, color)
            card_shadows.append(upper_right)
            lower_left = arcade.shape_list.create_ellipse_filled(
                x - card_width//2 + radius, y - card_height//2 + radius, 2*radius, 2*radius, color)
            card_shadows.append(lower_left)
            lower_right = arcade.shape_list.create_ellipse_filled(
                x + card_width//2 - radius, y - card_height//2 + radius, 2*radius, 2*radius, color)
            card_shadows.append(lower_right)
        self.card_shadows = card_shadows

    def add_token_shadow(self):
        """
        Draws the shadows behind the player's tokens
        """
        token_shadow = arcade.shape_list.ShapeElementList()
        color = constants.SHADOW_COLOR
        width = 400
        height = 100
        radius = 15
        x = 980
        y = 300
        # Rectangles
        wide_rect = arcade.shape_list.create_rectangle_filled(
            x, y, width, height - 2 * radius, color)
        token_shadow.append(wide_rect)
        tall_rect = arcade.shape_list.create_rectangle_filled(
            x, y, width - 2 * radius, height, color)
        token_shadow.append(tall_rect)
        # Corners
        upper_left = arcade.shape_list.create_ellipse_filled(
            x - width // 2 + radius, y + height // 2 - radius, 2 * radius, 2 * radius, color)
        token_shadow.append(upper_left)
        upper_right = arcade.shape_list.create_ellipse_filled(
            x + width // 2 - radius, y + height // 2 - radius, 2 * radius, 2 * radius, color)
        token_shadow.append(upper_right)
        lower_left = arcade.shape_list.create_ellipse_filled(
            x - width // 2 + radius, y - height // 2 + radius, 2 * radius, 2 * radius, color)
        token_shadow.append(lower_left)
        lower_right = arcade.shape_list.create_ellipse_filled(
            x + width // 2 - radius, y - height // 2 + radius, 2 * radius, 2 * radius, color)
        token_shadow.append(lower_right)

        self.token_shadow = token_shadow

    def maybe_start_ai(self):
        if self.game_loop.current_player.is_ai:
            arcade.schedule_once(self.ai_turn, 1.0)

    def ai_turn(self, delta_time):
        self.ai.take_turn()
        self.fill_board()
        self.lay_out_cards()
        self.update_score()
        # Change this to see the AI's board longer after they make their move
        arcade.schedule_once(self.finish_ai_turn, 5)

    def finish_ai_turn(self, delta_time):
        if self.game_loop.end_turn():
            self.placed_this_turn = []
            self.selected_card = None
            self.show_current_player()
            self.maybe_start_ai()

if __name__ == "__main__":
    game = GameWindow(constants.GAME_WIDTH, constants.GAME_HEIGHT, constants.WINDOW_TITLE,
                      game_state.GameLoop(["Charlie", "Ben", "Tristan"]))
    arcade.run()
