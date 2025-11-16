import pyglet
from settings import Settings
from scenes.base import BaseScene

WINDOW_WIDTH = Settings.WIDTH
WINDOW_HEIGHT = Settings.HEIGHT
TILE_SIZE = 32
GRID_WIDTH = 16
GRID_HEIGHT = 16
WALL = 0
VOID = 1
SEED = 2


class GameMap:
    def init(self):
        self.grid = []
        self._create_map()

    def _create_map(self):
        # 0 - стена, 1 - пустота, 2 - зерно
        template = [
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0],
            [0, 2, 0, 0, 2, 0, 0, 2, 2, 0, 0, 2, 0, 0, 2, 0],
            [0, 2, 0, 0, 2, 0, 0, 2, 2, 0, 0, 2, 0, 0, 2, 0],
            [0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0],
            [0, 2, 0, 0, 2, 0, 2, 0, 0, 2, 0, 2, 0, 0, 2, 0],
            [0, 2, 2, 2, 2, 0, 2, 2, 2, 2, 0, 2, 2, 2, 2, 0],
            [0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0],
            [0, 0, 0, 0, 2, 0, 2, 2, 2, 2, 0, 2, 0, 0, 0, 0],
            [0, 2, 2, 2, 2, 2, 2, 0, 0, 2, 2, 2, 2, 2, 2, 0],
            [0, 2, 0, 0, 2, 0, 2, 0, 0, 2, 0, 2, 0, 0, 2, 0],
            [0, 2, 0, 0, 2, 0, 2, 2, 2, 2, 0, 2, 0, 0, 2, 0],
            [0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0],
            [0, 2, 0, 0, 2, 0, 0, 2, 2, 0, 0, 2, 0, 0, 2, 0],
            [0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        ]

        self.grid = template.copy()

    def get_tile_type(self, x, y): #Получить тип клетки
        if 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT:
            return self.grid[y][x]
        return WALL

    def is_wall(self, x, y): #Является ли клетка стеной
        return self.get_tile_type(x, y) == WALL

    def check_collision(self, x, y): #Проверка коллизии со стеной ввод: координаты клетки, вывод - bool значение
        return self.is_wall(x, y)


class GameScene(BaseScene):
    def __init__(self, window):
        super().__init__(WINDOW_WIDTH, WINDOW_HEIGHT, "Pec-men")
        self.game_map = GameMap()
        self.colors = {WALL: (0, 0, 255), VOID: (0, 0, 0), SEED: (255, 255, 255)}
        self.batch = self.window.batch
        self.tile_sprites = []
        self._create_tile_sprites(window)

    def _create_tile_sprites(self, window):
        for y in range(GRID_HEIGHT):
            row_sprites = []
            for x in range(GRID_WIDTH):
                tile_type = self.game_map.grid[y][x]
                color = self.colors[tile_type]
                if tile_type == SEED:
                    sprite = pyglet.shapes.Circle(
                        x * TILE_SIZE + TILE_SIZE // 2,
                        y * TILE_SIZE + TILE_SIZE // 2,
                        3,
                        color=color,
                        batch=self.window.batch
                    )
                else:
                    sprite = pyglet.shapes.Rectangle(
                        x * TILE_SIZE,
                        y * TILE_SIZE,
                        TILE_SIZE,
                        TILE_SIZE,
                        color=color,
                        batch=self.batch
                    )
                row_sprites.append(sprite)
            self.tile_sprites.append(row_sprites)

    def activate(self):
        self.clear()
        self.batch.draw()

    def process_logic(dt):
        pass