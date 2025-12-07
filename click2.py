import time

import pygame
import random
import sys
pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((640, 480))

clock = pygame.time.Clock()

RED = 255, 0, 0
GREEN = 0, 255, 0
BLUE = 0, 0, 255
w = 200
d = 100
num = 0
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]
img = pygame.image.load("sticker.webp")
n_img = pygame.transform.scale(img, (200, 200))
rect = n_img.get_rect(topleft=(w, d))
f1 = pygame.font.Font(None, 50)
text1 = f1.render(f'Cъедено говна: {num}', True, (180, 0, 0))
text2 = f1.render(f'Лучший кликер для крутых типов!!!!!', True, (255, 0, 0))
play_but = pygame.image.load("play_button.png")
p_rect = play_but.get_rect(topleft=(240, 200))
pygame.mixer.music.load('music.mp3')

rx = 5
ry = 5

backgrounds = []
bg_files = ["1.jpg", "2.jpg", "3.jpg", "4.png", "5.jpg", "6.jpg", "7.jpg", "8.jpg"]
for i in bg_files:
    bg = pygame.image.load(i)
    s_bg = pygame.transform.scale(bg, (640, 480))
    backgrounds.append(s_bg)

artem = []
artem_files = ["sticker.webp", "sticker.png", "sticker2.png", "sticker3.png", "sticker4.png", "sticker5.png", "sticker6.png", "sticker7.png"]
img2 = n_img
running = True
l_time = time.time()
background = random.choice(backgrounds)
rect2 = background.get_rect(topleft=(0, 0))

game = False
pygame.mixer.music.play(loops=-1)
pygame.mixer.music.set_volume(0.1)

while running:











    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()



        if event.type == pygame.MOUSEBUTTONDOWN:
            mousepos = event.pos


            if p_rect.collidepoint(mousepos):
                game = True


            if rect.collidepoint(mousepos):
                num += 1
                text1 = f1.render(f'Cъедено говна: {num}', True, (180, 0, 0))







        cur_time = time.time()
        if cur_time - l_time >= 3:
            background = random.choice(backgrounds)
            l_time = cur_time


    if num >= 10:
        img2 = pygame.transform.scale(pygame.image.load(artem_files[1]), (200, 200))

    if num >= 50:
        img2 = pygame.transform.scale(pygame.image.load(artem_files[2]), (200, 200))
    if num >= 100:
        img2 = pygame.transform.scale(pygame.image.load(artem_files[3]), (200, 200))
    if num >= 150:
        img2 = pygame.transform.scale(pygame.image.load(artem_files[4]), (200, 200))

    if num >= 500:
        img2 = pygame.transform.scale(pygame.image.load(artem_files[5]), (200, 200))

    if num >= 1000:
        img2 = pygame.transform.scale(pygame.image.load(artem_files[6]), (200, 200))

    if num >= 10000:
        img2 = pygame.transform.scale(pygame.image.load(artem_files[7]), (200, 200))

    if game:
        screen.blit(background, rect2)
        screen.blit(img2, rect)
        screen.blit(text1,(150, 50))

    else:
        screen.blit(background, rect2)
        screen.blit(text2, (5, 50))
        screen.blit(play_but, p_rect)
    pygame.display.update()
    clock.tick(60)
