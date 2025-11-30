import pyglet
from objects.figure import Rect
from scenes.base import BaseScene
from objects.enemy import Ghost


class GameScene(BaseScene):
    def __init__(self, window):
        super().__init__(window)

        self.cell_size = 32
        self.map_width = 16
        self.map_height = 16

        self.game_map = self.create_map()

        self.map_elements = []
        self.create_map_elements()

        self.ghost = Ghost(1, 1, [200] * 3, self.window.batch)

    def create_map(self):
        game_map = [
            [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
            [2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2],
            [2, 3, 2, 2, 2, 3, 2, 2, 2, 2, 3, 2, 2, 2, 3, 2],
            [2, 3, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 3, 2],
            [2, 3, 2, 3, 2, 2, 2, 3, 3, 2, 2, 2, 3, 2, 3, 2],
            [2, 3, 3, 3, 2, 1, 3, 3, 3, 3, 1, 2, 3, 3, 3, 2],
            [2, 3, 2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2, 3, 2],
            [2, 3, 2, 3, 3, 3, 3, 1, 1, 3, 3, 3, 3, 2, 3, 2],
            [2, 3, 2, 2, 2, 2, 3, 1, 1, 3, 2, 2, 2, 2, 3, 2],
            [2, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 3, 2],
            [2, 3, 2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2, 3, 2],
            [2, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 3, 2],
            [2, 3, 2, 2, 2, 3, 2, 2, 2, 2, 3, 2, 2, 2, 3, 2],
            [2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2],
            [2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2],
            [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
        ]
        return game_map

    def create_map_elements(self):
        start_x = (self.window.width - self.map_width * self.cell_size) // 2
        start_y = (self.window.height - self.map_height * self.cell_size) // 2

        for y in range(self.map_height):
            for x in range(self.map_width):
                cell_type = self.game_map[y][x]
                pos_x = start_x + x * self.cell_size
                pos_y = start_y + y * self.cell_size

                if cell_type == 2:
                    wall = Rect(
                        x=pos_x, y=pos_y, width=self.cell_size, height=self.cell_size,
                        color=(0, 0, 255, 255), batch=self.window.batch
                    )
                    self.map_elements.append(wall)
                elif cell_type == 3:
                    seed = Rect(
                        x=pos_x + self.cell_size // 2 - 2, y=pos_y + self.cell_size // 2 - 2,
                        width=4, height=4, color=(255, 255, 255, 255),
                        batch=self.window.batch
                    )
                    self.map_elements.append(seed)

    def activate(self):


    def process_key_event(self, symbol, modifiers):
        if symbol == pyglet.window.key.ESCAPE:
            self.window.switch_scene("menu")
        elif symbol == pyglet.window.key.P:
            self.window.switch_scene("pause")

    def process_mouse_event(self, x, y, button, modifiers):
        pass

    def process_logic(self, dt):
        pacman_pos = [len(self.game_map) - 2, len(self.game_map) - 2]
        self.ghost.update(dt, self.game_map, pacman_pos)

    def is_wall(self, x, y):
        if self.game_map[x][y]==2:
            return True
        else:
            return False