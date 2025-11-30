import pyglet
import random
import math
from objects.figure import Rect, Circle
from objects.enemy import Ghost
from objects.pacman import Pacman
from objects.score import GameState
from scenes.base import BaseScene
from settings import Settings


class GameScene(BaseScene):
    def __init__(self, window, random_map=False):
        super().__init__(window)
        self.random_map = random_map

        self.cell_size = 32
        self.map_width = 16
        self.map_height = 16

        self.start_x = (self.window.width - self.map_width * self.cell_size) // 2
        self.start_y = (self.window.height - self.map_height * self.cell_size) // 2

        if random_map:
            self.game_map = self.generate_random_map()
        else:
            self.game_map = self.create_classic_map()

        self.map_elements = []
        self.seeds = []
        self.energizers = []
        self.create_map_elements()

        spawn_x, spawn_y = 1, 1
        self.pacman = Pacman(
            self.start_x, self.start_y, 
            spawn_x, spawn_y, self.cell_size,
            self.window.batch
        )
        
        ghost_positions = [
            (8, 8, (255, 0, 0), "blinky"),
            (8, 10, (255, 192, 203), "pinky"),
            (10, 8, (0, 255, 255), "inky"),
            (10, 10, (255, 165, 0), "clyde")
        ]
        
        self.ghosts = []
        for gx, gy, color, ghost_type in ghost_positions:
            ghost = Ghost(
                self.start_x + gx * self.cell_size,
                self.start_y + gy * self.cell_size,
                gx, gy, color, self.window.batch, ghost_type
            )
            self.ghosts.append(ghost)
        
        self.game_state = GameState()
        self.game_state.init(self.window)
        
        self.game_active = True
        self.total_seeds = len(self.seeds) + len(self.energizers)
        self.scare_timer = None

    def create_classic_map(self):
        game_map = [
            [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
            [2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2],
            [2, 3, 2, 2, 2, 3, 2, 2, 2, 2, 3, 2, 2, 2, 3, 2],
            [2, 3, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 3, 2],
            [2, 3, 2, 3, 2, 2, 2, 3, 3, 2, 2, 2, 3, 2, 3, 2],
            [2, 3, 3, 3, 2, 1, 3, 3, 3, 3, 1, 2, 3, 3, 3, 2],
            [2, 3, 2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2, 3, 2],
            [3, 3, 2, 3, 3, 3, 3, 1, 1, 3, 3, 3, 3, 2, 3, 3],
            [3, 3, 2, 2, 2, 2, 3, 1, 1, 3, 2, 2, 2, 2, 3, 3],
            [2, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 3, 2],
            [2, 3, 2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2, 3, 2],
            [2, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 3, 2],
            [2, 3, 2, 2, 2, 3, 2, 2, 2, 2, 3, 2, 2, 2, 3, 2],
            [2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2],
            [2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2],
            [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
        ]
        return game_map

    def generate_random_map(self):
        map_gen = Settings.map_gen
        
        game_map = [[2 for _ in range(self.map_width)] for _ in range(self.map_height)]
        
        rooms = []
        room_id = 0
        room_map = [[-1 for _ in range(self.map_width)] for _ in range(self.map_height)]
        
        for y in range(1, self.map_height - map_gen['room_size'], map_gen['room_spacing']):
            for x in range(1, self.map_width - map_gen['room_size'], map_gen['room_spacing']):
                room_cells = []
                for dy in range(map_gen['room_size']):
                    for dx in range(map_gen['room_size']):
                        if y + dy < self.map_height - 1 and x + dx < self.map_width - 1:
                            if random.random() < map_gen['chance_create_room']:
                                game_map[y + dy][x + dx] = 3
                                room_map[y + dy][x + dx] = room_id
                                room_cells.append((x + dx, y + dy))
                
                if room_cells:
                    rooms.append(room_cells)
                    room_id += 1
        
        connections = []
        
        for y in range(1, self.map_height - 1):
            for x in range(1, self.map_width - 2):
                if room_map[y][x] != -1 and room_map[y][x + 1] == -1 and room_map[y][x + 2] != -1 and room_map[y][x] != room_map[y][x + 2]:
                    if random.random() < map_gen['chance_horizontal_connection']:
                        connections.append((x + 1, y, 'h', room_map[y][x], room_map[y][x + 2]))
        
        for y in range(1, self.map_height - 2):
            for x in range(1, self.map_width - 1):
                if room_map[y][x] != -1 and room_map[y + 1][x] == -1 and room_map[y + 2][x] != -1 and room_map[y][x] != room_map[y + 2][x]:
                    if random.random() < map_gen['chance_vertical_connection']:
                        connections.append((x, y + 1, 'v', room_map[y][x], room_map[y + 2][x]))
        
        random.shuffle(connections)
        
        parent = list(range(room_id))
        
        def find(u):
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            return u
        
        def union(u, v):
            root_u = find(u)
            root_v = find(v)
            if root_u != root_v:
                parent[root_v] = root_u
                return True
            return False
        
        for x, y, direction, room1, room2 in connections:
            if union(room1, room2):
                game_map[y][x] = 3
                
                if direction == 'h':
                    if y > 1 and game_map[y - 1][x] == 2 and random.random() < map_gen['chance_extra_passage']:
                        game_map[y - 1][x] = 3
                    if y < self.map_height - 2 and game_map[y + 1][x] == 2 and random.random() < map_gen['chance_extra_passage']:
                        game_map[y + 1][x] = 3
                else:
                    if x > 1 and game_map[y][x - 1] == 2 and random.random() < map_gen['chance_extra_passage']:
                        game_map[y][x - 1] = 3
                    if x < self.map_width - 2 and game_map[y][x + 1] == 2 and random.random() < map_gen['chance_extra_passage']:
                        game_map[y][x + 1] = 3
        
        for y in range(1, self.map_height - 1):
            for x in range(1, self.map_width - 1):
                if game_map[y][x] == 3 and random.random() < map_gen['chance_turn_into_wall']:
                    passable_neighbors = 0
                    for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < self.map_width and 0 <= ny < self.map_height and game_map[ny][nx] != 2:
                            passable_neighbors += 1
                    
                    if passable_neighbors >= map_gen['min_passable_neighbors']:
                        game_map[y][x] = 2
        
        energizer_positions = []
        for _ in range(map_gen['energizer_count']):
            attempts = 0
            while attempts < 20:
                x, y = random.randint(2, self.map_width - 3), random.randint(2, self.map_height - 3)
                if game_map[y][x] == 3:
                    game_map[y][x] = 1
                    energizer_positions.append((x, y))
                    break
                attempts += 1
        
        game_map[1][1] = 3
        game_map[8][8] = 3
        game_map[8][9] = 3
        game_map[9][8] = 3
        game_map[9][9] = 3
        
        if game_map[1][1] == 1:
            game_map[1][1] = 3
        if game_map[8][8] == 1:
            game_map[8][8] = 3
        
        if Settings.tunnels['enabled']:
            for row in Settings.tunnels['left_tunnel_rows']:
                if 0 <= row < self.map_height:
                    game_map[row][0] = 3
            for row in Settings.tunnels['right_tunnel_rows']:
                if 0 <= row < self.map_height:
                    game_map[row][self.map_width - 1] = 3
        
        return game_map

    def create_map_elements(self):
        for y in range(self.map_height):
            for x in range(self.map_width):
                cell_type = self.game_map[y][x]
                pos_x = self.start_x + x * self.cell_size
                pos_y = self.start_y + y * self.cell_size

                if cell_type == 2:
                    wall = Rect(
                        x=pos_x, y=pos_y, width=self.cell_size, height=self.cell_size,
                        color=(0, 0, 255, 255), batch=self.window.batch
                    )
                    self.map_elements.append(wall)
                elif cell_type == 3:
                    seed = Circle(
                        x=pos_x + self.cell_size // 2, y=pos_y + self.cell_size // 2,
                        radius=2, color=(255, 255, 255, 255), batch=self.window.batch
                    )
                    self.seeds.append((seed, x, y))
                elif cell_type == 1:
                    energizer = Circle(
                        x=pos_x + self.cell_size // 2, y=pos_y + self.cell_size // 2,
                        radius=6, color=(255, 255, 255, 255), batch=self.window.batch
                    )
                    self.energizers.append((energizer, x, y))

    def activate(self):
        self.game_active = True
        self.game_state.reset()

    def process_key_event(self, symbol, modifiers):
        if symbol == pyglet.window.key.ESCAPE:
            self.window.switch_scene("menu")
        elif symbol == pyglet.window.key.P:
            self.window.switch_scene("pause")
        elif symbol == pyglet.window.key.SPACE:
            self.pacman.stop_movement()

    def process_mouse_event(self, x, y, button, modifiers):
        pass

    def check_collisions(self):
        pacman_x, pacman_y = self.pacman.get_grid_position()
        
        for seed_data in self.seeds[:]:
            seed, seed_x, seed_y = seed_data
            if pacman_x == seed_x and pacman_y == seed_y and seed.visible:
                seed.visible = False
                self.seeds.remove(seed_data)
                self.game_state.add_score(10)
                self.game_map[seed_y][seed_x] = 0
        
        for energizer_data in self.energizers[:]:
            energizer, energizer_x, energizer_y = energizer_data
            if pacman_x == energizer_x and pacman_y == energizer_y and energizer.visible:
                energizer.visible = False
                self.energizers.remove(energizer_data)
                self.game_state.add_score(50)
                self.game_map[energizer_y][energizer_x] = 0
                for ghost in self.ghosts:
                    ghost.set_scared(True)
                if self.scare_timer:
                    self.scare_timer.cancel()
                self.scare_timer = pyglet.clock.schedule_once(self.end_scare, 10.0)
        
        pacman_exact_x, pacman_exact_y = self.pacman.get_exact_position()
        for ghost in self.ghosts:
            ghost_x, ghost_y = ghost.get_exact_position()
            
            distance = math.sqrt((ghost_x - pacman_exact_x)**2 + (ghost_y - pacman_exact_y)**2)
            
            if distance < 0.8:
                if ghost.mode == "frightened":
                    ghost.respawn(self.game_map, (pacman_x, pacman_y))
                    self.game_state.add_score(200)
                else:
                    if not self.game_state.lose_life():
                        self.game_active = False
                        self.window.switch_scene("game_over", self.game_state.score)
                    else:
                        self.pacman.grid_x, self.pacman.grid_y = 1, 1
                        self.pacman.next_grid_x, self.pacman.next_grid_y = 1, 1
                        self.pacman.direction = (0, 0)
                        self.pacman.move_progress = 0
                        self.pacman.update_pixel_position()
                        pacman_pos = self.pacman.get_grid_position()
                        for ghost in self.ghosts:
                            ghost.respawn(self.game_map, pacman_pos)

    def end_scare(self, dt):
        for ghost in self.ghosts:
            ghost.set_scared(False)

    def process_logic(self, dt):
        if not self.game_active:
            return
            
        self.pacman.handle_keys(self.window.key_state)
        self.pacman.update(dt, self.game_map)
        
        pacman_pos = self.pacman.get_grid_position()
        pacman_dir = self.pacman.direction
        
        blinky_pos = self.ghosts[0].get_grid_position() if self.ghosts else None
        for ghost in self.ghosts:
            ghost.update(dt, self.game_map, pacman_pos, pacman_dir, blinky_pos)
            ghost.update_pixel_position(self.start_x, self.start_y, self.cell_size)
        
        self.check_collisions()
        
        if len(self.seeds) == 0 and len(self.energizers) == 0:
            self.game_active = False
            self.window.switch_scene("win", self.game_state.score)

    def is_wall(self, x, y):
        if 0 <= x < len(self.game_map[0]) and 0 <= y < len(self.game_map):
            return self.game_map[y][x] == 2
        return True

    def draw(self):
        self.game_state.draw()