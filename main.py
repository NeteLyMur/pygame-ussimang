import os
import pygame
import random

# See rida on vajalik, et pilves ei tekiks helivigu
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

pygame.init()
screen = pygame.display.set_mode((640, 360))
pygame.display.set_caption("ussimäng")
backgroundImage = pygame.image.load("taust.png")

clock = pygame.time.Clock()
running = True

while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    #screen.fill((30, 30, 30)) # Tumehall taust
   # pygame.draw.circle(screen, (80, 200, 120), (320, 180), 60) # Roheline ring
    screen.blit(backgroundImage, (0, 0))
    pygame.display.flip()
    clock.tick(60)
    
PINK = (255, 0, 128)
PURPLE = (255, 140, 255)
BABYPINK = (255, 171, 187)

pygame.quit()