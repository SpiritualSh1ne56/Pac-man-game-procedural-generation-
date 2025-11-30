import pyglet
from scenes.menu import MenuScene
from scenes.pause import PauseScene
from scenes.game import GameScene
from scenes.win import WinScene
from scenes.game_over import GameOverScene
from settings import Settings


class Game(pyglet.window.Window):
    def __init__(self):
        super().__init__(Settings.width, Settings.height, caption=Settings.title, vsync=True)
        r, g, b, a = Settings.bg_color
        pyglet.gl.glClearColor(r/255.0, g/255.0, b/255.0, a/255.0)

        try:
            self.set_location(Settings.window_x, Settings.window_y)
        except Exception:
            pass

        self.batch = pyglet.graphics.Batch()

        self.mouse_state = pyglet.window.mouse.MouseStateHandler()
        self.key_state = pyglet.window.key.KeyStateHandler()
        self.push_handlers(self.mouse_state)
        self.push_handlers(self.key_state)

        # Регистрируем сцены
        self.scenes = {
            "menu": MenuScene,
            "pause": PauseScene,
            "game": GameScene,
            "random_game": lambda window: GameScene(window, random_map=True),
            "win": WinScene,
            "game_over": GameOverScene,
        }
        self.current_scene = self.scenes["menu"](self)
        self.current_scene.activate()

    def on_draw(self):
        self.clear()
        self.batch.draw()
        if hasattr(self.current_scene, 'draw'):
            self.current_scene.draw()

    def update(self, dt):
        self.current_scene.process_logic(dt)

    def on_key_press(self, symbol, modifiers):
        if symbol == pyglet.window.key.ESCAPE:
            if isinstance(self.current_scene, MenuScene):
                pyglet.app.exit()
            else:
                self.switch_scene("menu")
            return
        self.current_scene.process_key_event(symbol, modifiers)

    def on_mouse_press(self, x, y, button, modifiers):
        self.current_scene.process_mouse_event(x, y, button, modifiers)

    def run(self):
        pyglet.clock.schedule_interval(self.update, 1 / Settings.fps)
        pyglet.app.run()

    def switch_scene(self, scene_name: str, *args, **kwargs):
        self.batch = pyglet.graphics.Batch()
        new_scene = self.scenes[scene_name](self, *args, **kwargs)
        self.current_scene = new_scene
        self.current_scene.activate()