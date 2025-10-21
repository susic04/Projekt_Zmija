import pygame
import os
import sys

def get_asset_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class Hrana_jabuka:
    def __init__(self, pozicija):
        self.slika = pygame.image.load(get_asset_path(r"assets\slike\slika_jabuke.png")).convert_alpha()
        self.slika = pygame.transform.scale(self.slika, (20, 20))
        self.rect = self.slika.get_rect()
        self.postavi_poziciju(pozicija)

    def postavi_poziciju(self, nova_pozicija):
        self.pozicija = nova_pozicija
        self.rect.center = self.pozicija

    def crtaj_hranu(self, ekran):
        ekran.blit(self.slika, self.rect)
class Hrana_banana:
    def __init__(self, pozicija):
        self.slika = pygame.image.load(get_asset_path(r"assets\slike\slika_banane.png")).convert_alpha()
        self.slika = pygame.transform.scale(self.slika, (20, 20))
        self.rect = self.slika.get_rect()
        self.postavi_poziciju(pozicija)

    def postavi_poziciju(self, nova_pozicija):
        self.pozicija = nova_pozicija
        self.rect.center = self.pozicija

    def crtaj_hranu(self, ekran):
        ekran.blit(self.slika, self.rect)
