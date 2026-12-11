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

zivoty = 3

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
                strely.append(nova)
            
            if event.key == pygame.K_r and zivoty <= 0:
                zivoty = 3
                skore = 0
                hrac.ship.x = (600 / 2 - 25)
                strely.clear()
                
                for nepriatel in nepriatelia:
                    nepriatel.reset()
                    nepriatel.nepriatel.y = randint(-400,-40)
        
    
    screen.fill("black")
    
    if zivoty <= 0:
        text = font.render("KONIEC HRY", True, "red")
        screen.blit(text, (210, 130))
        
        text = font.render("Skore: " + str(skore) , True, "white")
        screen.blit(text, (240, 180))
        
        text = font.render("Stlac R pre novu hru", True, "white")
        screen.blit(text, (170, 230))
        
        pygame.display.flip()
        clock.tick(60)
        continue
    
    keys = pygame.key.get_pressed()
    hrac.pohyb(keys)
    for nepriatel in nepriatelia:
        nepriatel.pohyb()
        if nepriatel.nepriatel.y >= 400:
            zivoty -= 1
            nepriatel.reset()
        
        if zivoty <= 0:
            break
    
    for strela in strely.copy():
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
    
    text = font.render("Zivoty: " + str(zivoty), True, "white")
    screen.blit(text, (450,10))
    
    pygame.display.flip()
    clock.tick(60)
    
