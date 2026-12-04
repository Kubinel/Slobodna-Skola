import Hrac
import Strela
import Nepriatel
import pygame
from random import randint

pygame.init()
screen = pygame.display.set_mode((600,400))
clock = pygame.time.Clock()

hrac = Hrac.Hrac(275, 325)

nepriatelia = []
for i in range(3):
    nepriatel = Nepriatel.Nepriatel(
            randint(0, 560),
            randint(-400, -40)
        )
    nepriatelia.append(nepriatel)

running = True
strely = []
skore = 0
font = pygame.font.SysFont("arial", 30)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                nova = Strela.Strela(
                    hrac.ship.centerx,
                    hrac.ship.y
                    )
                strely.append(nova) # toto
    
    screen.fill("black")
    
    keys = pygame.key.get_pressed()
    hrac.pohyb(keys)
    for nepriatel in nepriatelia: #toto
        nepriatel.pohyb()
    
    for strela in strely:
        strela.pohyb()
        strela.vykresli(screen)
        
        if strela.strela.bottom < 0:
            strely.remove(strela)
        
        else:
            for nepriatel in nepriatelia:
                if strela.strela.colliderect(nepriatel.nepriatel):
                    strely.remove(strela)
                    nepriatel.reset()
                    skore += 1
                    break
    
    hrac.vykresli(screen)
    
    for nepriatel in nepriatelia: #toto
        nepriatel.vykresli(screen)
    
    text = font.render("Skore: " + str(skore), True, "white")
    screen.blit(text, (10,10))
    
    pygame.display.flip()
    clock.tick(60)
    
