import time

import pygame
import random
import sys
pygame.init()

screen = pygame.display.set_mode((640, 480))

clock = pygame.time.Clock()

RED = 255, 0, 0
GREEN = 0, 255, 0
BLUE = 0, 0, 255
w = 0
d = 0

colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]
img = pygame.image.load("sticker.webp")
n_img = pygame.transform.scale(img, (200, 200))
rect = n_img.get_rect(topleft=(w, d))
f1 = pygame.font.Font(None, 50)
text1 = f1.render('АРТЕМ ЛОХ!!!!', True, (180, 0, 0))
rx = 5
ry = 5



running = True
while running:
    color = random.choice(colors)
    time.sleep(0.1)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()


    w += ry
    d += rx
    if w <= 0:
        ry = abs(ry)

    elif w >= 640 - 200:
        ry = -abs(ry)

    if d <= 0:
        rx = abs(rx)
    elif d >= 480 - 200:
        rx = -abs(rx)

    rect.topleft = (w, d)

    screen.fill(color)
    screen.blit(n_img, rect)
    screen.blit(text1,(200, 200))
    pygame.display.update()
    clock.tick(60)
