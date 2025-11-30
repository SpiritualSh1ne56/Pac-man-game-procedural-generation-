import pyglet
from objects.text import Text
from objects.button import Button
from scenes.base import BaseScene

class GameOverScene(BaseScene):
    def __init__(self, window, score=0):
        super().__init__(window)
        self.score = score
        
        center_x = window.width // 2
        center_y = window.height // 2
        
        self.title = Text(
            "GAME OVER", x=center_x, y=center_y + 100, 
            font_name="Times New Roman", font_size=72,
            color=(255, 0, 0, 255), anchor_x='center', batch=self.window.batch
        )
        
        self.score_text = Text(
            f"Final Score: {self.score}", x=center_x, y=center_y, 
            font_name="Times New Roman", font_size=36,
            color=(255, 255, 255, 255), anchor_x='center', batch=self.window.batch
        )
        
        self.menu_button = Button(
            center_x - 70, center_y - 100, "MAIN MENU", batch=self.window.batch
        )

    def activate(self):
        pass

    def process_key_event(self, symbol, modifiers):
        if symbol == pyglet.window.key.ESCAPE or symbol == pyglet.window.key.ENTER:
            self.window.switch_scene("menu")

    def process_mouse_event(self, x, y, button, modifiers):
        if button == pyglet.window.mouse.LEFT:
            if self.menu_button.inside_button(x, y):
                self.window.switch_scene("menu")

    def process_logic(self, dt: float):
        pass