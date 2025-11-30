import pyglet
from pyglet import shapes
from .base import BaseObject

class Pacman(BaseObject):
    def __init__(self, start_x, start_y, grid_x, grid_y, cell_size, batch=None):
        super().__init__(start_x + grid_x * cell_size + cell_size // 2, 
                        start_y + grid_y * cell_size + cell_size // 2, batch)
        self.start_x = start_x
        self.start_y = start_y
        self.cell_size = cell_size
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.next_grid_x = grid_x
        self.next_grid_y = grid_y
        self.direction = (0, 0)
        self.next_direction = (0, 0)
        self.speed = 5.33
        self.move_progress = 0
        self.radius = cell_size // 2 - 2
        self.color = (255, 255, 0)
        
        self.shape = shapes.Circle(
            self.x, self.y, self.radius,
            color=self.color, batch=batch
        )
        
        self.mouth_open = False
        self.animation_timer = 0

    def handle_keys(self, key_state):
        dx, dy = 0, 0
        
        if key_state[pyglet.window.key.W]:
            dy = 1
        elif key_state[pyglet.window.key.S]:
            dy = -1
        elif key_state[pyglet.window.key.A]:
            dx = -1
        elif key_state[pyglet.window.key.D]:
            dx = 1
            
        if (dx, dy) != (0, 0):
            self.next_direction = (dx, dy)

    def stop_movement(self):
        self.direction = (0, 0)
        self.next_direction = (0, 0)
        self.next_grid_x = self.grid_x
        self.next_grid_y = self.grid_y
        self.move_progress = 0

    def can_move_to(self, game_map, x, y):
        if 0 <= x < len(game_map[0]) and 0 <= y < len(game_map):
            return game_map[y][x] != 2
        return False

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

    def update(self, dt, game_map):
        self.animation_timer += dt
        if self.animation_timer >= 0.2:
            self.mouth_open = not self.mouth_open
            self.animation_timer = 0
        
        if self.move_progress == 0:
            teleported = self.check_tunnel_teleport(game_map)
            if teleported:
                self.update_pixel_position()
        
        if self.move_progress == 0:
            next_x = self.grid_x + self.next_direction[0]
            next_y = self.grid_y + self.next_direction[1]
            
            if self.can_move_to(game_map, next_x, next_y):
                self.direction = self.next_direction
                self.next_grid_x = next_x
                self.next_grid_y = next_y
            elif self.direction != (0, 0):
                next_x = self.grid_x + self.direction[0]
                next_y = self.grid_y + self.direction[1]
                if not self.can_move_to(game_map, next_x, next_y):
                    self.direction = (0, 0)
                    self.next_grid_x = self.grid_x
                    self.next_grid_y = self.grid_y
        
        if self.direction != (0, 0):
            self.move_progress += self.speed * dt
            
            if self.move_progress >= 1:
                self.grid_x = self.next_grid_x
                self.grid_y = self.next_grid_y
                self.move_progress = 0
                
                self.check_tunnel_teleport(game_map)
                
                next_x = self.grid_x + self.direction[0]
                next_y = self.grid_y + self.direction[1]
                if not self.can_move_to(game_map, next_x, next_y):
                    self.direction = (0, 0)
                    self.next_grid_x = self.grid_x
                    self.next_grid_y = self.grid_y
                else:
                    self.next_grid_x = next_x
                    self.next_grid_y = next_y
        
        self.update_pixel_position()

    def update_pixel_position(self):
        current_x = self.grid_x + (self.next_grid_x - self.grid_x) * self.move_progress
        current_y = self.grid_y + (self.next_grid_y - self.grid_y) * self.move_progress
        
        self.x = self.start_x + current_x * self.cell_size + self.cell_size // 2
        self.y = self.start_y + current_y * self.cell_size + self.cell_size // 2
        
        self.shape.x = self.x
        self.shape.y = self.y

    def get_grid_position(self):
        return (self.grid_x, self.grid_y)

    def get_exact_position(self):
        current_x = self.grid_x + (self.next_grid_x - self.grid_x) * self.move_progress
        current_y = self.grid_y + (self.next_grid_y - self.grid_y) * self.move_progress
        return (current_x, current_y)

    def get_pixel_position(self):
        return (self.x, self.y)

    def draw(self):
        if self.visible and self.batch is None:
            self.shape.draw()