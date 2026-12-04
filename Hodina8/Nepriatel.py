import pygame
from random import randint

class Nepriatel():
    def __init__(self, x, y):
        self.nepriatel = pygame.Rect(x, y, 40, 40)
    
    def vykresli(self, screen):
        pygame.draw.rect(screen, "green", self.nepriatel)
    
    def pohyb(self):
        self.nepriatel.y += 2

    def reset(self):
        self.nepriatel.y = -40
        self.nepriatel.x = randint(0, 560)

