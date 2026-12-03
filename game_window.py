"""
Here lives the GUI!

oh boy here we go...
"""

import arcade
import game_board
import game_state
import math

SCREEN_WIDTH = 1440
SCREEN_HEIGHT = 900
SCREEN_TITLE = "Harmonies"
ANIMAL_SCALE = 0.3
ROOT3 = math.sqrt(3)
SHOP_SCALE = 0.6
TOKEN_SCALE = 1.0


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
        self.token_spots = self.token_spots()
        # self.players = player_list
        self.game_board = game_board.GameBoard()
        self.board_hexes, self.hex_centers = self.board_hexes()


        # Initialize sprites
        self.all_sprites = arcade.SpriteList()
        self.clickable_sprites = arcade.SpriteList()
        self.holding = arcade.SpriteList()

        for token in self.token_spots:
            self.clickable_sprites.append(token)

        self.bear = arcade.Sprite("Sprites/GrizzlyBear.png", ANIMAL_SCALE)
        self.bear.bottom = 10
        self.bear.right = self.width - 10
        self.all_sprites.append(self.bear)
        self.clickable_sprites.append(self.bear)

        self.flamingo = arcade.Sprite("Sprites/Flamingo.png", ANIMAL_SCALE)
        self.flamingo.top = self.height - 10
        self.flamingo.right = self.width - 10
        self.all_sprites.append(self.flamingo)
        self.clickable_sprites.append(self.flamingo)

        self.alligator = arcade.Sprite("Sprites/Alligator.png", ANIMAL_SCALE)
        self.alligator.bottom = self.height/2
        self.alligator.right = self.width - 10
        self.all_sprites.append(self.alligator)
        self.clickable_sprites.append(self.alligator)

        self.token_shop = arcade.Sprite("Sprites/TokenShop.png", SHOP_SCALE)
        self.token_shop.center_x = 950
        self.token_shop.center_y = 600
        self.all_sprites.append(self.token_shop)



    def on_draw(self):
        self.clear()
        self.card_shadows.draw()
        self.board_hexes.draw()
        self.all_sprites.draw()
        self.token_spots.draw()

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
            # Click on a token




    def on_mouse_motion(self, x, y, dx, dy):
        for sprite in self.holding:
            sprite.center_x = x
            sprite.center_y = y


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
        y = initial_y - hex_center_offset*coordinates[1] * ROOT3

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
            edge_points = [(x - hex_size,y - hex_size/ROOT3), (x - hex_size, y + hex_size/ROOT3),
                           (x, y + 2*hex_size/ROOT3), (x + hex_size, y + hex_size/ROOT3),
                           (x + hex_size, y - hex_size/ROOT3), (x, y - 2*hex_size/ROOT3)]
            for i in range(6):
                triangle = arcade.shape_list.create_triangles_filled_with_colors(
                    [(x, y), edge_points[i], edge_points[(i + 1)%6]], color_sequence)
                board_hexes.append(triangle)
        return board_hexes, hex_centers

    def token_spots(self):
        token_spots = arcade.SpriteList()
        coords = ((819,635),(982,751),(1150,635),(1095,440),(875,440))
        for i in range(len(coords)):
            token = arcade.Sprite(self.game_loop.token_shop[i][0].sprite_img, TOKEN_SCALE)
            token.center_x = coords[i][0]
            token.center_y = coords[i][1]
            print(f"Token {i + 1} at {token.center_x}, {token.center_y}")
            token_spots.append(token)

        return token_spots

    def on_hex(self, x, y):
        for hex in self.game_board.hexes:
            hex_x, hex_y = self.hex_to_grid(hex.coordinates)
            if math.sqrt((hex_x - x)**2 + (hex_y - y)**2) < 68:
                return hex
        return None

    def on_token_shop(self, x, y):
        for coords in ((819,635),(982,751),(1150,635),(1095,440),(875,440)):
            if math.sqrt((coords[0] - x)**2 + (coords[1] - y)**2) < 68:
                return self.game_loop.token_shop[coords]

# Main
if __name__ == "__main__":
    game = GameWindow(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, game_state.GameLoop(["f","g"]))
    arcade.run()