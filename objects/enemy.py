import pyglet
import random


class Ghost:
    def __init__(self, grid_x, grid_y, color, batch):
        self.grid_x = grid_x  # Позиция в клетках карты
        self.grid_y = grid_y
        self.color = color
        self.speed = 0.01  # Скорость перемещения между клетками
        self.direction = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
        self.size = 32
        self.scared = False
        self.move_progress = 0  # Прогресс движения между клетками

        # Создаем квадрат
        self.square = pyglet.shapes.Rectangle(
            grid_x * self.size, grid_y * self.size,
            self.size, self.size, color=color, batch=batch
        )

    def update(self, dt, game_map, pacman_position):

        # Если еще движемся к следующей клетке
        if self.move_progress < 1:
            self.move_progress += self.speed
            # Плавно перемещаем квадрат
            next_x = self.grid_x + self.direction[0]
            next_y = self.grid_y + self.direction[1]
            self.square.x = (self.grid_x + (next_x - self.grid_x) * self.move_progress) * self.size
            self.square.y = (self.grid_y + (next_y - self.grid_y) * self.move_progress) * self.size
            return

        # Достигли следующей клетки
        self.grid_x += self.direction[0]
        self.grid_y += self.direction[1]
        self.move_progress = 0

        # Выбираем следующее направление
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        possible_directions = []

        for dx, dy in directions:
            next_x = self.grid_x + dx
            next_y = self.grid_y + dy

            # Проверяем, можно ли идти в этом направлении
            # 2 - стена, остальное можно проходить
            if (0 <= next_x < len(game_map[0]) and
                    0 <= next_y < len(game_map) and
                    game_map[next_y][next_x] != 2):  # Не стена
                possible_directions.append((dx, dy))

        if possible_directions:
            pacman_grid_x, pacman_grid_y = pacman_position

            if self.scared:
                # Убегаем от Пакмана
                best_direction = None
                max_distance = -1

                for dx, dy in possible_directions:
                    next_x = self.grid_x + dx
                    next_y = self.grid_y + dy
                    # Манхэттенское расстояние
                    distance = abs(next_x - pacman_grid_x) + abs(next_y - pacman_grid_y)
                    if distance > max_distance:
                        max_distance = distance
                        best_direction = (dx, dy)
            else:
                # Преследуем Пакмана
                best_direction = None
                min_distance = float('inf')

                for dx, dy in possible_directions:
                    next_x = self.grid_x + dx
                    next_y = self.grid_y + dy
                    # Манхэттенское расстояние
                    distance = abs(next_x - pacman_grid_x) + abs(next_y - pacman_grid_y)
                    if distance < min_distance:
                        min_distance = distance
                        best_direction = (dx, dy)

            self.direction = best_direction or random.choice(possible_directions)

    def set_scared(self, scared):
        """Устанавливает состояние испуга"""
        self.scared = scared

    def get_position(self):
        """Возвращает текущую позицию в клетках карты"""
        return (self.grid_x, self.grid_y)

    def get_pixel_position(self):
        """Возвращает текущую позицию в пикселях"""
        return (self.square.x, self.square.y)