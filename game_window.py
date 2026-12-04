"""
Here lives the GUI!

oh boy here we go...
"""

import arcade
import game_board
import game_state
import math
import constants

class GameWindow(arcade.Window):
    """
    Main window containing game board and cards
    """

    def __init__(self, width, height, title, game_loop):

        super().__init__(width, height, title)
        arcade.set_background_color((236,226,197,100))
        self.game_loop = game_loop
        self.setup()

    def setup(self):

        # Initialize static elements
        self.card_shadows = self.card_shadows()
        # self.players = player_list
        self.game_board = game_board.GameBoard()
        self.board_hexes, self.hex_centers = self.board_hexes()


        # Initialize sprites
        self.token_spots = self.token_spots()
        self.clickable_sprites = arcade.SpriteList()
        self.holding = arcade.SpriteList()
        self.animal_sprites = arcade.SpriteList() # Just for fun, delete before finishing game

        bear = arcade.Sprite("Sprites/GrizzlyBear.png", constants.ANIMAL_SCALE)
        bear.bottom = 10
        bear.right = self.width - 10
        self.animal_sprites.append(bear)
        self.clickable_sprites.append(bear)

        flamingo = arcade.Sprite("Sprites/Flamingo.png", constants.ANIMAL_SCALE)
        flamingo.top = self.height - 10
        flamingo.right = self.width - 10
        self.animal_sprites.append(flamingo)
        self.clickable_sprites.append(flamingo)

        alligator = arcade.Sprite("Sprites/Alligator.png", constants.ANIMAL_SCALE)
        alligator.bottom = self.height/2
        alligator.right = self.width - 10
        self.animal_sprites.append(alligator)
        self.clickable_sprites.append(alligator)

        self.token_shop = arcade.Sprite("Sprites/TokenShop.png", constants.SHOP_SCALE)
        self.token_shop.center_x = 950
        self.token_shop.center_y = 600
        self.animal_sprites.append(self.token_shop)



    def on_draw(self):
        self.clear()
        self.card_shadows.draw()
        self.board_hexes.draw()
        self.animal_sprites.draw()
        self.token_spots.draw()
        # self.tokens_taken.draw()

    def on_mouse_release(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            # Click on a hex
            if self.on_hex(x, y) is not None:
                hex = self.on_hex(x, y)

            if len(self.holding) == 0:
                for sprite in self.clickable_sprites:
                    if sprite.collides_with_point((x, y)):
                        if sprite in self.clickable_sprites:
                            sprite.center_x = x
                            sprite.center_y = y
                        self.holding.append(sprite)
            else:
                for sprite in self.holding:
                    self.holding.remove(sprite)
                    sprite.center_x = x
                    sprite.center_y = y
            # Click on a card
            # Click on the token shop
            if self.on_token_shop(x, y) != -1:
                chosen_pile = self.game_loop.token_shop[self.on_token_shop(x, y)]
                while chosen_pile:
                    self.game_loop.tokens_taken.append(chosen_pile.pop())
            # Click on a token




    def on_mouse_motion(self, x, y, dx, dy):
        for sprite in self.holding:
            sprite.center_x = x
            sprite.center_y = y

    def update(self):
        pass


    def card_shadows(self):
        card_shadows = arcade.shape_list.ShapeElementList()
        # To change card shadow dimensions, spacing, color, change these values
        color = (195, 180, 165, 255)
        card_width = 160
        card_height = 220
        radius = 15
        spacing = 20
        # Create the shapes
        y = self.height - (card_height//2 + spacing - 5)
        for x in range(card_width//2 + spacing, 4*(card_width + spacing) + card_width//2, card_width + spacing):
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
        return card_shadows

    def hex_to_grid(self, coordinates):
        hex_center_offset = 70
        initial_x = 90
        initial_y = 575
        x = initial_x + 2 * hex_center_offset * coordinates[0] + hex_center_offset * coordinates[1]
        y = initial_y - hex_center_offset*coordinates[1] * constants.ROOT3

        return x,y

    def board_hexes(self):
        board_hexes = arcade.shape_list.ShapeElementList()
        hex_centers = []
        # To change token dimensions, spacing, color, change these values
        color = (210, 210, 190, 255)
        color_sequence = [color, color, color]
        hex_size = 68
        # Create the shapes
        for hex in self.game_board.hexes:
            x, y = self.hex_to_grid(hex.coordinates)
            hex_centers.append((x, y))
            # Build a hex out of triangles
            edge_points = [(x - hex_size,y - hex_size/constants.ROOT3), (x - hex_size, y + hex_size/constants.ROOT3),
                           (x, y + 2*hex_size/constants.ROOT3), (x + hex_size, y + hex_size/constants.ROOT3),
                           (x + hex_size, y - hex_size/constants.ROOT3), (x, y - 2*hex_size/constants.ROOT3)]
            for i in range(6):
                triangle = arcade.shape_list.create_triangles_filled_with_colors(
                    [(x, y), edge_points[i], edge_points[(i + 1)%6]], color_sequence)
                board_hexes.append(triangle)
        return board_hexes, hex_centers

    def token_spots(self):
        token_spots = arcade.SpriteList()
        coords = ((822,633),(983,751),(1148,633),(1093,440),(877,440))
        for i in range(len(coords)):
            token1 = arcade.Sprite(self.game_loop.token_shop[i][0].sprite_img, constants.SHOP_TOKEN_SCALE)
            token2 = arcade.Sprite(self.game_loop.token_shop[i][1].sprite_img, constants.SHOP_TOKEN_SCALE)
            token3 = arcade.Sprite(self.game_loop.token_shop[i][2].sprite_img, constants.SHOP_TOKEN_SCALE)
            token1.center_x = coords[i][0]
            token1.center_y = coords[i][1] + 25
            token_spots.append(token1)
            token2.center_x = coords[i][0] - 30
            token2.center_y = coords[i][1] - 18
            token_spots.append(token2)
            token3.center_x = coords[i][0] + 30
            token3.center_y = coords[i][1] - 18
            token_spots.append(token3)

        return token_spots

    def on_hex(self, x, y):
        for hex in self.game_board.hexes:
            hex_x, hex_y = self.hex_to_grid(hex.coordinates)
            if math.sqrt((hex_x - x)**2 + (hex_y - y)**2) < 68:
                return hex
        return None

    def on_token_shop(self, x, y):
        coords = ((819,635),(982,751),(1150,635),(1095,440),(875,440))
        for i in range(len(coords)):
            if math.sqrt((coords[i][0] - x)**2 + (coords[i][1] - y)**2) < 68:
                return i
        return -1

# Main
if __name__ == "__main__":
    game = GameWindow(constants.GAME_WIDTH, constants.GAME_HEIGHT, constants.WINDOW_TITLE, game_state.GameLoop(["f","g"]))
    arcade.run()