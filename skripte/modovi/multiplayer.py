import pygame
import sys
import random
from zmija import Zmija, ZutaZmija
from hrana import Hrana
from menu import Menu
from portal import Portal
import os

def get_asset_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

pygame.init()
pygame.display.set_caption("Zmija")
zaslon = pygame.display.set_mode((800, 400))
sat = pygame.time.Clock()
dno_pozadina = pygame.image.load(get_asset_path(r"assets\slike\pozadina.png"))
skalirana_slika = pygame.transform.scale(dno_pozadina, (800, 400))
font = pygame.font.SysFont(None, 60)
mali_font = pygame.font.SysFont(None, 30)
menu_font = pygame.font.SysFont("arial", 40)
menu = Menu(zaslon, menu_font)
menu.active = True

portal = Portal(30, 30)
portal.direkcija_portala()
SEGMENT_SIRINA = 10
SEGMENT_VISINA = 10
brzina = 4
start_x, start_y = 200, 200
start_x1, start_y1 = 400, 200
CRNA = (0, 0, 0)
SIVA = (50, 50, 50)
BIJELA = (255, 255, 255)
OVERLAY = (0, 0, 0, 180)
def nova_pozicija_hrane():
    x = random.randint(0, 800 - 40)
    y = random.randint(0, 400 - 40)
    return (x, y)


def reset_igre():
    global zmija, zmija1, hrana, dx, dy, dx1, dy1, game_over, pobjednik
    pobjednik = ""
    pozicija_zmije = [(start_x - i * SEGMENT_SIRINA, start_y) for i in range(15)]
    pozicija_zmije1 = [(start_x1 - i * SEGMENT_SIRINA, start_y1) for i in range(15)]
    zmija = Zmija(pozicija_zmije, SEGMENT_SIRINA, SEGMENT_VISINA)
    zmija1 = ZutaZmija(pozicija_zmije1, SEGMENT_SIRINA, SEGMENT_VISINA)
    try:
        hrana.postavi_poziciju(nova_pozicija_hrane())
    except NameError:
        hrana = Hrana(nova_pozicija_hrane())
    dx, dy = brzina, 0
    dx1, dy1 = brzina, 0
    game_over = False
reset_igre()

def kordinate_ulaz_portala():
    x = random.randint(0, 800 - 40)
    y = random.randint(0, 400 - 40)
    return (x, y)
def kordinate_izlaz_portala():
    x = random.randint(0, 800 - 40)
    y = random.randint(0, 400 - 40)
    return (x, y)
ulaz_pozicija = kordinate_ulaz_portala()
izlaz_pozicija = kordinate_izlaz_portala()

def kolizija_zmije_i_portala():
    global zmija, zmija1, ulaz_pozicija, izlaz_pozicija
    glava_zmije = pygame.Rect(zmija.pozicija[0][0], zmija.pozicija[0][1], SEGMENT_SIRINA, SEGMENT_VISINA)
    glava_zmije1 = pygame.Rect(zmija1.pozicija[0][0], zmija1.pozicija[0][1], SEGMENT_SIRINA, SEGMENT_VISINA)

    ulaz = pygame.Rect(ulaz_pozicija[0], ulaz_pozicija[1], 30, 30)

    if glava_zmije.colliderect(ulaz):
        zmija.pozicija[0] = izlaz_pozicija
    if glava_zmije1.colliderect(ulaz):
        zmija1.pozicija[0] = izlaz_pozicija

while True:
    for event in pygame.event.get():
        menu.handle_event(event, reset_callback=reset_igre)
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if not game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w and dy == 0:
                dx, dy = 0, -brzina
            elif event.key == pygame.K_s and dy == 0:
                dx, dy = 0, brzina
            elif event.key == pygame.K_d and dx == 0:
                dx, dy = brzina, 0
            elif event.key == pygame.K_a and dx == 0:
                dx, dy = -brzina, 0
            elif event.key == pygame.K_UP and dy1 == 0:
                dx1, dy1 = 0, -brzina
            elif event.key == pygame.K_DOWN and dy1 == 0:
                dx1, dy1 = 0, brzina
            elif event.key == pygame.K_RIGHT and dx1 == 0:
                dx1, dy1 = brzina, 0
            elif event.key == pygame.K_LEFT and dx1 == 0:
                dx1, dy1 = -brzina, 0
        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                reset_igre()

    if not game_over and not menu.active:
        zmija.pomakni(dx, dy)
        zmija1.pomakni(dx1, dy1)
        kolizija_zmije_i_portala()

        glava_rect = pygame.Rect(zmija.pozicija[0][0], zmija.pozicija[0][1], SEGMENT_SIRINA, SEGMENT_VISINA)
        glava_rect1 = pygame.Rect(zmija1.pozicija[0][0], zmija1.pozicija[0][1], SEGMENT_SIRINA, SEGMENT_VISINA)
        hrana_rect = hrana.rect

        if zmija.game_over(zmija, zmija.pozicija):
            game_over = True
            pobjednik = "ČESTITAMO! Žuta zmija je pobjedila!"

        if zmija1.game_over(zmija1, zmija1.pozicija):
            game_over = True
            pobjednik = "ČESTITAMO! Zelena zmija je pobjedila!"

        if glava_rect.colliderect(hrana_rect):
            zmija.rast_zmije(6)
            hrana.postavi_poziciju(nova_pozicija_hrane())

        if glava_rect1.colliderect(hrana_rect):
            zmija1.rast_zmije(6)
            hrana.postavi_poziciju(nova_pozicija_hrane())

        if zmija.pozicija[0] in zmija1.pozicija[1:]:
            game_over = True
            pobjednik = "ČESTITAMO! Žuta zmija je pobjedila!"

        if zmija1.pozicija[0] in zmija.pozicija[1:]:
            game_over = True
            pobjednik = "ČESTITAMO! Zelena zmija je pobjedila!"

    zaslon.blit(skalirana_slika, (0, 0))
    portal.prikaz(zaslon, ulaz_pozicija, izlaz_pozicija)
    hrana.crtaj_hranu(zaslon)
    zmija.crtaj_zmiju(zaslon)
    zmija1.crtaj_zmiju(zaslon)

    if menu.active:
        menu.draw()

    if game_over:
        overlay = pygame.Surface((800, 400), pygame.SRCALPHA)
        overlay.fill(OVERLAY)
        zaslon.blit(overlay, (0, 0))

        popup = pygame.Rect(200, 80, 400, 240)
        pygame.draw.rect(zaslon, SIVA, popup)
        pygame.draw.rect(zaslon, BIJELA, popup, 5)

        tekst = font.render("Game Over", True, BIJELA)
        pobjednik_tekst = mali_font.render(pobjednik, True, BIJELA)
        podtekst = mali_font.render("Pritisni SPACE da pokušaš ponovno!", True, BIJELA)

        zaslon.blit(tekst, (popup.centerx - tekst.get_width() // 2, popup.top + 30))
        zaslon.blit(pobjednik_tekst, (popup.centerx - pobjednik_tekst.get_width() // 2, popup.top + 100))
        zaslon.blit(podtekst, (popup.centerx - podtekst.get_width() // 2, popup.top + 170))

    pygame.display.update()
    sat.tick(60)