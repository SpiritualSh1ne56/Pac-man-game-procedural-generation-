import pyglet
from constants import *

class GameState:
    def init(self, window):
        self.window = window
        self.score = 0
        self.lives = 3
        self.high_score = 0
        
        self.score_label = pyglet.text.Label(
            f'Счет: {self.score}',
            font_name='Arial',
            font_size=16,
            x=10,
            y=window.height - 20,
            color=WHITE
        )
        
        self.lives_label = pyglet.text.Label(
            f'Жизни: {self.lives}',
            font_name='Arial',
            font_size=16,
            x=window.width - 80,
            y=window.height - 20,
            color=WHITE
        )
        
    def add_score(self, points):
        self.score += points
        self.score_label.text = f'Счет: {self.score}'
        if self.score > self.high_score:
            self.high_score = self.score
            
    def lose_life(self):
        self.lives -= 1
        self.lives_label.text = f'Жизни: {self.lives}'
        return self.lives > 0
        
    def reset(self):
        self.score = 0
        self.lives = 3
        self.score_label.text = f'Счет: {self.score}'
        self.lives_label.text = f'Жизни: {self.lives}'
        
    def draw(self):
        self.score_label.draw()
        self.lives_label.draw()

