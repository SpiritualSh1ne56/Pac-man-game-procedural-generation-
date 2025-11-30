import pyglet

class GameState:
    def init(self, window):
        self.window = window
        self.score = 0
        self.lives = 3
        self.high_score = 0
        
        self.score_label = pyglet.text.Label(
            f'Score: {self.score}',
            font_name='Arial',
            font_size=16,
            x=10,
            y=window.height - 30,
            color=(255, 255, 255, 255),
            batch=self.window.batch
        )
        
        self.lives_label = pyglet.text.Label(
            f'Lives: {self.lives}',
            font_name='Arial',
            font_size=16,
            x=window.width - 80,
            y=window.height - 30,
            color=(255, 255, 255, 255),
            batch=self.window.batch
        )
        
    def add_score(self, points):
        self.score += points
        self.score_label.text = f'Score: {self.score}'
        if self.score > self.high_score:
            self.high_score = self.score
            
    def lose_life(self):
        self.lives -= 1
        self.lives_label.text = f'Lives: {self.lives}'
        return self.lives > 0
        
    def reset(self):
        self.score = 0
        self.lives = 3
        self.score_label.text = f'Score: {self.score}'
        self.lives_label.text = f'Lives: {self.lives}'
        
    def draw(self):
        # Labels рисуются через batch, этот метод может быть пустым
        # или использоваться для дополнительной отрисовки
        pass