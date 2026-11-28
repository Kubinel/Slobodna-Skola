import pygame

class Nepriatel():
    def __init__(self, x, y):
        self.nepriatel = pygame.Rect(x, y, 40, 40)
    
    def vykresli(self, screen):
        pygame.draw.rect(screen, "green", self.nepriatel)
    
    def pohyb(self):
        self.nepriatel.y += 2
