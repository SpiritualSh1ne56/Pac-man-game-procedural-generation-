import pyglet
from objects import Button, Text
from scenes.base import BaseScene


class MenuScene(BaseScene):
    def __init__(self, window):
        super().__init__(window)
        
        center_x = window.width // 2
        center_y = window.height // 2
        
        self.title = Text(
            "PACMAN", x=center_x, y=center_y + 150, 
            font_name="Times New Roman", font_size=48,
            color=(255, 255, 0, 255), anchor_x='center', batch=self.window.batch
        )
        
        self.start_button = Button(
            center_x - 70, center_y + 30, "CLASSIC MAP", batch=self.window.batch
        )
        
        self.random_button = Button(
            center_x - 70, center_y - 40, "RANDOM MAP", batch=self.window.batch
        )
        
        self.quit_button = Button(
            center_x - 70, center_y - 110, "QUIT", batch=self.window.batch
        )
        
        self.instructions = Text(
            "Use WASD to move", 
            x=center_x, y=center_y - 180, font_size=16,
            color=(255, 255, 255, 255), anchor_x='center', batch=self.window.batch
        )

    def activate(self):
        pass

    def process_key_event(self, symbol, modifiers):
        if symbol in (pyglet.window.key.SPACE, pyglet.window.key.ENTER):
            self.window.switch_scene("game")
        elif symbol == pyglet.window.key.ESCAPE:
            pyglet.app.exit()

    def process_mouse_event(self, x, y, button, modifiers):
        if button == pyglet.window.mouse.LEFT:
            if self.start_button.inside_button(x, y):
                self.window.switch_scene("game")
            elif self.random_button.inside_button(x, y):
                self.window.switch_scene("random_game")
            elif self.quit_button.inside_button(x, y):
                pyglet.app.exit()

    def process_logic(self, dt: float):
        pass