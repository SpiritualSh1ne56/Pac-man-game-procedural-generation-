import pyglet
import random
import math
from .base import BaseObject

class Ghost(BaseObject):
    def __init__(self, pixel_x, pixel_y, grid_x, grid_y, color, batch, ghost_type="blinky"):
        super().__init__(pixel_x, pixel_y, batch)
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.next_grid_x = grid_x
        self.next_grid_y = grid_y
        self.color = color
        self.ghost_type = ghost_type
        self.speed = 2.67
        self.direction = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
        self.size = 32
        self.scared = False
        self.move_progress = 0
        self.target_cell = None
        self.mode = "chase"
        self.mode_timer = 0
        self.mode_duration = 20
        self.respawn_timer = 0
        self.respawn_delay = 5
        
        self.shape = pyglet.shapes.Rectangle(
            pixel_x, pixel_y,
            self.size, self.size, color=color, batch=batch
        )

    def check_tunnel_teleport(self, game_map):
        from settings import Settings
        
        if not Settings.tunnels['enabled']:
            return False
            
        if self.grid_x == 0 and self.grid_y in Settings.tunnels['left_tunnel_rows']:
            self.grid_x = len(game_map[0]) - 1
            self.next_grid_x = self.grid_x
            return True
            
        elif self.grid_x == len(game_map[0]) - 1 and self.grid_y in Settings.tunnels['right_tunnel_rows']:
            self.grid_x = 0
            self.next_grid_x = self.grid_x
            return True
            
        return False

    def update(self, dt, game_map, pacman_position, pacman_direction, blinky_position=None):
        if self.mode == "respawn":
            self.respawn_timer += dt
            if self.respawn_timer >= self.respawn_delay:
                self.mode = "chase"
                self.respawn_timer = 0
            return
        
        if self.move_progress == 0:
            teleported = self.check_tunnel_teleport(game_map)
            if teleported:
                return
        
        self.mode_timer += dt
        if self.mode_timer >= self.mode_duration:
            self.mode_timer = 0
            self.mode = "scatter" if self.mode == "chase" else "chase"
        
        if self.mode == "frightened":
            self.target_cell = self.get_random_target()
        elif self.mode == "scatter":
            self.target_cell = self.get_scatter_target()
        else:
            self.target_cell = self.calculate_chase_target(game_map, pacman_position, pacman_direction, blinky_position)
        
        if self.move_progress < 1:
            self.move_progress += self.speed * dt
            return

        self.grid_x = self.next_grid_x
        self.grid_y = self.next_grid_y
        self.move_progress = 0

        self.check_tunnel_teleport(game_map)

        self.choose_next_direction(game_map)

    def update_pixel_position(self, start_x, start_y, cell_size):
        if self.mode == "respawn":
            self.visible = (int(self.respawn_timer * 4) % 2 == 0)
        else:
            self.visible = True
            
        current_x = self.grid_x + (self.next_grid_x - self.grid_x) * self.move_progress
        current_y = self.grid_y + (self.next_grid_y - self.grid_y) * self.move_progress
        
        self.x = start_x + current_x * cell_size
        self.y = start_y + current_y * cell_size
        
        self.shape.x = self.x
        self.shape.y = self.y

    def get_exact_position(self):
        current_x = self.grid_x + (self.next_grid_x - self.grid_x) * self.move_progress
        current_y = self.grid_y + (self.next_grid_y - self.grid_y) * self.move_progress
        return (current_x, current_y)

    def get_farthest_respawn_point(self, game_map, pacman_position):
        pac_x, pac_y = pacman_position
        farthest_point = None
        max_distance = -1
        
        for y in range(len(game_map)):
            for x in range(len(game_map[0])):
                if game_map[y][x] != 2:
                    distance = math.sqrt((x - pac_x)**2 + (y - pac_y)**2)
                    
                    if distance > max_distance:
                        max_distance = distance
                        farthest_point = (x, y)
        
        return farthest_point or (8, 8)

    def respawn(self, game_map, pacman_position):
        respawn_point = self.get_farthest_respawn_point(game_map, pacman_position)
        self.grid_x, self.grid_y = respawn_point
        self.next_grid_x, self.next_grid_y = respawn_point
        
        self.mode = "respawn"
        self.respawn_timer = 0
        self.move_progress = 0
        
        self.set_scared(False)

    def get_random_target(self):
        return (random.randint(0, 15), random.randint(0, 15))

    def get_scatter_target(self):
        if self.ghost_type == "blinky":
            return (15, 15)
        elif self.ghost_type == "pinky":
            return (0, 15)
        elif self.ghost_type == "inky":
            return (15, 0)
        elif self.ghost_type == "clyde":
            return (0, 0)

    def calculate_chase_target(self, game_map, pacman_position, pacman_direction, blinky_position):
        pac_x, pac_y = pacman_position
        
        if self.ghost_type == "blinky":
            return pac_x, pac_y
            
        elif self.ghost_type == "pinky":
            dx, dy = pacman_direction
            target_x = pac_x + dx * 4
            target_y = pac_y + dy * 4
            
            if target_x < 0: target_x = 0
            if target_x >= len(game_map[0]): target_x = len(game_map[0]) - 1
            if target_y < 0: target_y = 0
            if target_y >= len(game_map): target_y = len(game_map) - 1
            
            return target_x, target_y
            
        elif self.ghost_type == "inky":
            if blinky_position:
                blinky_x, blinky_y = blinky_position
                dx, dy = pacman_direction
                pivot_x = pac_x + dx * 2
                pivot_y = pac_y + dy * 2
                
                target_x = 2 * pivot_x - blinky_x
                target_y = 2 * pivot_y - blinky_y
                
                if target_x < 0: target_x = 0
                if target_x >= len(game_map[0]): target_x = len(game_map[0]) - 1
                if target_y < 0: target_y = 0
                if target_y >= len(game_map): target_y = len(game_map) - 1
                
                return target_x, target_y
            else:
                return pac_x, pac_y
                
        elif self.ghost_type == "clyde":
            distance = abs(self.grid_x - pac_x) + abs(self.grid_y - pac_y)
            if distance > 8:
                return pac_x, pac_y
            else:
                return 0, 0

    def choose_next_direction(self, game_map):
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        possible_directions = []
        
        if self.mode == "frightened":
            for dx, dy in directions:
                next_x = self.grid_x + dx
                next_y = self.grid_y + dy
                
                if (0 <= next_x < len(game_map[0]) and
                        0 <= next_y < len(game_map) and
                        game_map[next_y][next_x] != 2):
                    possible_directions.append((dx, dy))
            
            if possible_directions:
                self.direction = random.choice(possible_directions)
                self.next_grid_x = self.grid_x + self.direction[0]
                self.next_grid_y = self.grid_y + self.direction[1]
            return
        
        reverse_dir = (-self.direction[0], -self.direction[1])
        
        for dx, dy in directions:
            if (dx, dy) == reverse_dir:
                continue
                
            next_x = self.grid_x + dx
            next_y = self.grid_y + dy
            
            if (0 <= next_x < len(game_map[0]) and
                    0 <= next_y < len(game_map) and
                    game_map[next_y][next_x] != 2):
                possible_directions.append((dx, dy))
        
        if not possible_directions:
            possible_directions = [reverse_dir]
        
        if self.target_cell:
            best_direction = None
            
            if self.mode == "scatter" or (self.ghost_type == "clyde" and self.target_cell == (0, 0)):
                min_distance = float('inf')
                for dx, dy in possible_directions:
                    next_x = self.grid_x + dx
                    next_y = self.grid_y + dy
                    distance = abs(next_x - self.target_cell[0]) + abs(next_y - self.target_cell[1])
                    if distance < min_distance:
                        min_distance = distance
                        best_direction = (dx, dy)
            else:
                min_distance = float('inf')
                for dx, dy in possible_directions:
                    next_x = self.grid_x + dx
                    next_y = self.grid_y + dy
                    distance = abs(next_x - self.target_cell[0]) + abs(next_y - self.target_cell[1])
                    if distance < min_distance:
                        min_distance = distance
                        best_direction = (dx, dy)
            
            self.direction = best_direction or random.choice(possible_directions)
            self.next_grid_x = self.grid_x + self.direction[0]
            self.next_grid_y = self.grid_y + self.direction[1]

    def set_scared(self, scared):
        self.scared = scared
        if scared:
            self.mode = "frightened"
            self.shape.color = (0, 0, 255)
        else:
            if self.mode == "frightened":
                self.mode = "chase"
            self.shape.color = self.color

    def get_grid_position(self):
        return (self.grid_x, self.grid_y)

    def get_pixel_position(self):
        return (self.shape.x, self.shape.y)