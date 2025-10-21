from zmija import Zmija
import random
import pygame
import sys
import os
from hrana import Hrana_jabuka
from hrana import Hrana_banana
from portal import Portal
from menu import Menu

def get_asset_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

SEGMENT_SIRINA = 10
SEGMENT_VISINA = 10
brzina = 4

dx, dy = brzina, 0
start_x, start_y = 200, 200

pozicija_zmije = [(start_x - i * SEGMENT_SIRINA, start_y) for i in range(15)]


sat = pygame.time.Clock()
zaslon = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Zmija - SinglePlayer")
pozadina = pygame.image.load(get_asset_path(r"assets\\slike\\pozadina.png")).convert()
pygame.init()
zmija = Zmija((pozicija_zmije), SEGMENT_SIRINA, SEGMENT_VISINA)

sirina_ekrana = zaslon.get_width()
visina_ekrana = zaslon.get_height()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w and dy == 0:
                dx, dy = 0, -brzina
            elif event.key == pygame.K_s and dy == 0:
                dx, dy = 0, brzina
            elif event.key == pygame.K_a and dx == 0:
                dx, dy = -brzina, 0
            elif event.key == pygame.K_d and dx == 0:
                dx, dy = brzina, 0


    zmija.pomakni(dx, dy)

    
    glava_x, glava_y = zmija.pozicija[0]

    glava_x = glava_x % sirina_ekrana
    glava_y = glava_y % visina_ekrana


    zmija.pozicija[0] = (glava_x, glava_y)

    zaslon.blit(pozadina, (0, 0))
    zmija.crtaj_zmiju(zaslon)
    pygame.display.update()
    sat.tick(60)
