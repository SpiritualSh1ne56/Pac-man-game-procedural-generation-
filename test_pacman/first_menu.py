import pyglet
from pyglet import shapes


class Pacman(pyglet.sprite.Sprite):
    def __init__(self, img, batch):
        super().__init__(img, batch=batch)
        self.x = 200
        self.y = 200

        self.speed = [3, 2]

    def logic(self):
        self.x += self.speed[0]
        self.y += self.speed[1]

        if not (0 <= self.x <= 600 - 100):
            self.speed[0] *= -1
        if not (0 <= self.y <= 400 - 100):
            self.speed[1] *= -1


class GameWindow(pyglet.window.Window):
    def __init__(self):
        super().__init__(700, 400, "Pac - Man")
        image = pyglet.image.load('/home/s103/pacPrj/pacman-vorona/test_pacman/puc_man.png')
        self.batch = pyglet.graphics.Batch()
        self.ball = Pacman(image, self.batch)
        self.text = pyglet.text.Label("Pac - Man", 300, 100, batch=self.batch)

        self.keys = pyglet.window.key.KeyStateHandler()
        self.push_handlers(self.keys)
        pyglet.clock.schedule_interval(self.update, 1 / 60.0)

    def update(self, dt):
        # self.ball.logic()
        pass

    def on_draw(self):
        self.clear()
        self.batch.draw()

    def run(self):
        pyglet.app.run()
class buttons(pyglet.window.Window):


if __name__ == "__main__":
    window = GameWindow()
    window.run()
