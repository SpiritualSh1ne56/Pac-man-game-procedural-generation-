
import pyglet
from objects.button import Button
from objects.text import Text
from objects.figure import Circle
from scenes.base import BaseScene

from application import Game
def main():
    game = Game()





    # from pyglet import resource, font

    # resource.add_font('action_man.ttf')
    # action_man = font.load('Action Man')
    class MenuScene(BaseScene):
        def __init__(self, window):
            super().__init__(window)
            self.label = Text(
                "PAC -MAN", x=400, y=700, font_name="Atari Kids", font_size=36,
                color=(255, 255, 255, 255), batch=self.window.batch
            )
            self.push_button1 = Button(400, 200, "Start", batch=self.window.batch)
            self.push_button2 = Button(400, 130, "Settings", batch=self.window.batch)
            self.push_button3 = Button(400, 60, "Quit", batch=self.window.batch)
            self.ball = Circle(x=50, y=400, radius=50, color=(255, 0, 0), batch=self.window.batch)
            self.ball1 = Circle(x=50, y=400, radius=8, color=(255, 255, 255), batch=self.window.batch)
            self.ball2 = Circle(x=200, y=300, radius=8, color=(255, 255, 255), batch=self.window.batch)
            self.ball3 = Circle(x=70, y=100, radius=8, color=(255, 255, 255), batch=self.window.batch)
            self.ball4 = Circle(x=150, y=500, radius=8, color=(255, 255, 255), batch=self.window.batch)
            self.speed = 120  # px/s

        def edit_config(self):
            pass

        def process_key_event(self, symbol, modifiers):
            if symbol in (pyglet.window.key.SPACE, pyglet.window.key.P):
                self.window.switch_scene("pause")

        def process_mouse_event(self, x, y, button1, button2, button3, modifiers):
            print("1 Кнопка нажата")
            if button1 == pyglet.window.mouse.LEFT and self.push_button1.inside_button(x, y):
                game.run()
                print("Кнопка нажата")
            print("2 Кнопка нажата")
            if button2 == pyglet.window.mouse.LEFT and self.push_button2.inside_button(x, y):
                self.edit_config()
                print("Кнопка нажата")

            if button3 == pyglet.window.mouse.LEFT and self.push_button3.inside_button(x, y):
                self.window.close()
                print("Кнопка нажата")


        def process_logic(self, dt: float):
            self.ball.set_position(self.ball.shape.x + self.speed * dt, self.ball.shape.y)
            if self.ball.shape.x - self.ball.radius > self.window.width:
                self.ball.set_position(-self.ball.radius, self.ball.shape.y)

    game.run()


if __name__ == "__main__":
    main()
