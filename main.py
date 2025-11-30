import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from application import Game


def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()