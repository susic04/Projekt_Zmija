import pygame
import random
import os
import sys

def get_asset_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class Portal:
    def __init__(self, sirina, visina):
        self.sirina = sirina
        self.visina = visina
        self.portal_ulaz = None
        self.portal_izlaz = None
        self.smjer_ulaza = None  

    def direkcija_portala(self):
        lista_direkcija = [0, 90, 180, 270]

        ulaz_img = pygame.image.load(get_asset_path(r"assets\slike\slika_ulaza_portala.png")).convert_alpha()
        ulaz_img = pygame.transform.scale(ulaz_img, (self.sirina, self.visina))

        izlaz_img = pygame.image.load(get_asset_path(r"assets\slike\slika_izlaza_portala.png")).convert_alpha()
        izlaz_img = pygame.transform.scale(izlaz_img, (self.sirina, self.visina))

        kut_ulaz = random.choice(lista_direkcija)
        kut_izlaz = (kut_ulaz + 180) % 360

        self.portal_ulaz = pygame.transform.rotate(ulaz_img, kut_ulaz)
        self.portal_izlaz = pygame.transform.rotate(izlaz_img, kut_izlaz)

        if kut_ulaz == 0:
            self.smjer_ulaza = "desno"
        elif kut_ulaz == 90:
            self.smjer_ulaza = "gore"
        elif kut_ulaz == 180:
            self.smjer_ulaza = "lijevo"
        elif kut_ulaz == 270:
            self.smjer_ulaza = "dolje"

    def prikaz(self, zaslon, pozicija_ulaza, pozicija_izlaza):
        if self.portal_ulaz and self.portal_izlaz:
            zaslon.blit(self.portal_ulaz, pozicija_ulaza)
            zaslon.blit(self.portal_izlaz, pozicija_izlaza)
