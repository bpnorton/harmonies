"""
Start Window for the game of Harmonies.
"""

import arcade
from arcade import gui
import constants
import game_state
from game_window import GameWindow

class StartWindow(arcade.Window):
    """
    Start menu allowing players to input their names
    """

    def __init__(self, width, height, title):

        super().__init__(width, height, title)
        # Set window background color
        arcade.set_background_color(constants.BACKGROUND_COLOR)
        # Initialize GUI manager
        self.manager = gui.UIManager()
        self.manager.enable()
        self.player_names = []
        self.setup()

    def setup(self):
        """
        Set up the GUI for the start window
        """
        center_x = constants.START_WIDTH / 2
        # Initialize title
        self.manager.add(gui.UILabel(x=0, y=480, text="Welcome To The Game Of",
                                     text_color=(236, 226, 197, 100),
                                     font_name=("Big Caslon", "Academy Engraved LET", "Arial"),
                                     font_size=20, width=constants.START_WIDTH, align="center"))
        self.manager.add(gui.UILabel(x = 0, y = 360, text = "HARMONIES",
                                     text_color = (236,226,197,100),
                                     font_name = ("Big Caslon", "Academy Engraved LET", "Arial"),
                                     font_size = 80,
                                     width = constants.START_WIDTH, align = "center"))
        # Initialize text boxes
        box_width = 400
        boxes = []
        for i in range(4):
            box = gui.UIInputText(x=center_x - box_width / 2, y=300 - 60 * i, height=50,
                                  width=box_width,
                                  font_name=("Big Caslon", "Academy Engraved LET", "Arial"),
                                  font_size=20, border_width=3, text_color=(0, 0, 0, 100),
                                  border_color=(236, 226, 197, 100))
            self.manager.add(box)
            boxes.append(box)

        self.manager.add(gui.UILabel(x=center_x - box_width/2, y=350,
                                     text="Please enter your player names:",
                                     text_color=(236, 226, 197, 100), font_size=12,
                                     font_name=("Big Caslon", "Academy Engraved LET", "Arial"),
                                     width=constants.START_WIDTH, align="left"))

        # Initialize button
        # NOTE: changed this a little bit, but revert if you'd like
        button_width = 200
        button = gui.UIFlatButton(x = center_x - button_width/2, y = 60, width = button_width,
                                  height=40,
                                  text = "Submit", text_color= (236, 226, 246, 100),
                                  font_name = ("Big Caslon", "Academy Engraved LET", "Arial"),
                                  font_size = 20)
        self.manager.add(button)

        @button.event("on_click")
        def on_submit(_event):
            names = [box.text.strip() for box in boxes if box.text.strip()]
            if names:
                self.player_names = names
                self.manager.disable()
                self.close()

        # Initialize animals
        self.all_sprites = arcade.SpriteList()

        self.bear = arcade.Sprite("Sprites/Bear.png", constants.START_ANIMAL_SCALE)
        self.bear.bottom = 10
        self.bear.left = self.width - 150
        self.all_sprites.append(self.bear)

        self.macaw = arcade.Sprite("Sprites/Macaw.png", constants.START_ANIMAL_SCALE / 3)
        self.macaw.bottom = 425
        self.macaw.right = 130
        self.all_sprites.append(self.macaw)

        self.peacock = arcade.Sprite("Sprites/Peacock.png", constants.START_ANIMAL_SCALE)
        self.peacock.bottom = 10
        self.peacock.right = 150
        self.all_sprites.append(self.peacock)


    def on_draw(self):
        self.clear()
        self.manager.draw()
        self.all_sprites.draw()

    def on_mouse_release(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            pass

def main():
    """
    Main function
    """
    start = StartWindow(constants.START_WIDTH, constants.START_HEIGHT, constants.WINDOW_TITLE)
    arcade.run()
    if not start.player_names:  # didn't submit
        return
    GameWindow(constants.GAME_WIDTH, constants.GAME_HEIGHT, constants.WINDOW_TITLE,
               game_state.GameLoop(start.player_names))
    arcade.run()


# Main
if __name__ == "__main__":
    main()
