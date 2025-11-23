import pyglet
from pyglet.graphics import Batch
from scenes.game import GameScene
from objects.enemy import Ghost
from scenes.base import BaseScene


class GhostScene(BaseScene):
    def __init__(self, window):
        super().__init__(window)
        self.ghost = Ghost(1, 1, [200] * 3, self.window.batch)

    def process_logic(self, dt: float):
        pacman_pos = [len(self.data) - 2, len(self.data) - 2]
        self.ghost.update(dt, self.data, pacman_pos)

    def process_key_event(self, symbol, modifiers):
        if symbol in (pyglet.window.key.SPACE, pyglet.window.key.P):
            self.window.switch_scene("menu")
