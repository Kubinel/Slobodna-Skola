import Hrac
import Strela
import Nepriatel
import pygame

pygame.init()
screen = pygame.display.set_mode((600,400))
clock = pygame.time.Clock()

hrac = Hrac.Hrac(275, 325)
nepriatel = Nepriatel.Nepriatel(200, 0)

running = True
strely = [] # toto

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
    nepriatel.pohyb()
    
    for strela in strely: # toto
        strela.pohyb() # toto
        strela.vykresli(screen) # toto
        
        if strela.strela.bottom < 0:
            strely.remove(strela)
    
    hrac.vykresli(screen)
    nepriatel.vykresli(screen)
    pygame.display.flip()
    clock.tick(60)

