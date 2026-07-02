import os
import sys
import pygame


def _asset_path(filename):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, 'assets', filename)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', filename)


class BowlSound:
    def __init__(self):
        pygame.mixer.init()
        self._path = _asset_path('bowl.mp3')

    def play(self):
        pygame.mixer.music.load(self._path)
        pygame.mixer.music.play()
