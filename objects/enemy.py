import pyglet
import math
import random
from constants import *


class Ghost:
    def __init__(self, x, y, color, name):
        self.x = x
        self.y = y
        self.color = color
        self.name = name
        self.speed = GHOST_SPEED
        self.direction = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
        self.radius = CELL_SIZE // 2 - 2
        self.scared = False
        self.scared_timer = 0
        self.scared_colors = [(0, 0, 255, 255), (255, 255, 255, 255)]  # Мигание при испугеq

    def draw(self):
        # Тело призрака
        body_color = self.scared_colors[int(self.scared_timer * 10) % 2] if self.scared else self.color

        # Рисуем тело (полукруг + прямоугольник)
        vertices = []
        colors = []

        # Верхняя часть (полукруг)
        num_segments = 20
        for i in range(num_segments + 1):
            angle = math.pi * i / num_segments
            vertices.extend([
                self.x + self.radius * math.cos(angle),
                self.y + self.radius * math.sin(angle) + self.radius
            ])
            colors.extend(body_color)

        # Нижняя часть (прямоугольник с "ногами")
        vertices.extend([
            self.x - self.radius, self.y + self.radius,
            self.x + self.radius, self.y + self.radius,
            self.x + self.radius, self.y,
            self.x + self.radius * 0.6, self.y,
            self.x + self.radius * 0.6, self.y - self.radius * 0.3,
            self.x + self.radius * 0.2, self.y - self.radius * 0.3,
            self.x + self.radius * 0.2, self.y,
            self.x - self.radius * 0.2, self.y,
            self.x - self.radius * 0.2, self.y - self.radius * 0.3,
            self.x - self.radius * 0.6, self.y - self.radius * 0.3,
            self.x - self.radius * 0.6, self.y,
            self.x - self.radius, self.y
        ])

        for _ in range(13):  # 13 вершин в нижней части
            colors.extend(body_color)

        # Рисуем тело
        pyglet.graphics.draw(
            len(vertices) // 2, pyglet.gl.GL_TRIANGLE_FAN,
            ('v2f', vertices[:2 * (num_segments + 3)]),  # Верхняя часть + начало нижней
            ('c4B', colors[:4 * (num_segments + 3)])
        )

        pyglet.graphics.draw(
            11, pyglet.gl.GL_TRIANGLE_FAN,  # Нижняя часть
            ('v2f', vertices[2 * (num_segments + 1):]),
            ('c4B', colors[4 * (num_segments + 1):])
        )

        # Глаза (только если не испуган)
        if not self.scared:
            eye_radius = self.radius // 3
            # Левый глаз
            pyglet.graphics.draw(4, pyglet.gl.GL_QUADS,
                                 ('v2f', [self.x - eye_radius, self.y + self.radius * 0.5,
                                          self.x - eye_radius + eye_radius * 2, self.y + self.radius * 0.5,
                                          self.x - eye_radius + eye_radius * 2,
                                          self.y + self.radius * 0.5 - eye_radius * 2,
                                          self.x - eye_radius, self.y + self.radius * 0.5 - eye_radius * 2]),
                                 ('c4B', [255, 255, 255, 255] * 4)
                                 )
            # Правый глаз
            pyglet.graphics.draw(4, pyglet.gl.GL_QUADS,
                                 ('v2f', [self.x + eye_radius, self.y + self.radius * 0.5,
                                          self.x + eye_radius + eye_radius * 2, self.y + self.radius * 0.5,
                                          self.x + eye_radius + eye_radius * 2,
                                          self.y + self.radius * 0.5 - eye_radius * 2,
                                          self.x + eye_radius, self.y + self.radius * 0.5 - eye_radius * 2]),
                                 ('c4B', [255, 255, 255, 255] * 4)
                                 )

    def update(self, dt, game_map, pacman_position):
        # Обновление таймера испуга
        if self.scared:
            self.scared_timer += dt
            if self.scared_timer > 10:  # 10 секунд испуга
                self.scared = False
                self.scared_timer = 0

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        # Простой ИИ: случайное движение с небольшим преследованием
        if random.random() < 0.05 or game_map.is_wall(
                self.x + self.direction[0] * self.speed,
                self.y + self.direction[1] * self.speed
        ):
            possible_directions = []
            for dx, dy in directions:
                if (dx, dy) != (-self.direction[0], -self.direction[1]):  # Не разворачиваемся
                    test_x = self.x + dx * self.speed
                    test_y = self.y + dy * self.speed
                    if not game_map.is_wall(test_x, test_y):
                        possible_directions.append((dx, dy))

            if possible_directions:
                # Если испуган - убегаем, иначе - преследуем
                if self.scared:
                    self.direction = random.choice(possible_directions)
                else:
                    # Простое преследование
                    pacman_x, pacman_y = pacman_position
                    best_direction = None
                    min_distance = float('inf')

                    for dx, dy in possible_directions:
                        new_x = self.x + dx * self.speed
                        new_y = self.y + dy * self.speed
                        distance = math.sqrt((new_x - pacman_x) ** 2 + (new_y - pacman_y) ** 2)
                        if distance < min_distance:
                            min_distance = distance
                            best_direction = (dx, dy)

                    self.direction = best_direction or random.choice(possible_directions)

        # Движение
        new_x = self.x + self.direction[0] * (self.speed * 0.5 if self.scared else self.speed)
        new_y = self.y + self.direction[1] * (self.speed * 0.5 if self.scared else self.speed)

        if not game_map.is_wall(new_x, new_y):
            self.x = new_x
            self.y = new_y

        # Телепортация через туннели
        if self.x < 0:
            self.x = WINDOW_WIDTH
        elif self.x > WINDOW_WIDTH:
            self.x = 0

    def get_position(self):
        return (self.x, self.y)

    def set_scared(self, scared):
        self.scared = scared
        if scared:
            self.scared_timer = 0

    def is_scared(self):
        return self.scared