import pygame
import sys
import random
import os
import math
from zmija import Zmija, ZutaZmija
from hrana import Hrana_banana
from hrana import Hrana_jabuka 
from menu import Menu
from portal import Portal

def get_asset_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

SEGMENT_SIRINA = 10
SEGMENT_VISINA = 10
brzina = 4
start_x, start_y = 200, 200
start_x1, start_y1 = 400, 200
CRNA = (0, 0, 0)
SIVA = (50, 50, 50)
BIJELA = (255, 255, 255)
ZUTA = (255, 255, 0)
ZELENA = (0, 255, 0)
OVERLAY = (0, 0, 0, 180)

portal_brojac = 0
portal_timer = 0
PORTAL_INTERVAL = 5000  
MIN_UDALJENOST = 100    

score_zute = 1
score_zelene = 1

def nova_pozicija_hrane_jabuke():
    x = random.randint(0, 800 - 40)
    y = random.randint(0, 400 - 40)
    return (x, y)

def udaljenost_između_točaka(točka1, točka2):
    return math.sqrt((točka1[0] - točka2[0])**2 + (točka1[1] - točka2[1])**2)

def kordinate_ulaz_portala():
    x = random.randint(0, 800 - 40)
    y = random.randint(0, 400 - 40)
    return (x, y)

def kordinate_izlaz_portala():
    x = random.randint(0, 800 - 40)
    y = random.randint(0, 400 - 40)
    return (x, y)

def kordinate_ulaz_portala_sigurne(izlaz_pozicija):
    max_pokušaja = 50
    pokušaj = 0
    
    while pokušaj < max_pokušaja:
        x = random.randint(0, 800 - 40)
        y = random.randint(0, 400 - 40)
        nova_pozicija = (x, y)
        
        if udaljenost_između_točaka(nova_pozicija, izlaz_pozicija) >= MIN_UDALJENOST:
            return nova_pozicija
        
        pokušaj += 1
    
    return (random.randint(0, 800 - 40), random.randint(0, 400 - 40))

def kordinate_izlaz_portala_sigurne(ulaz_pozicija):
    max_pokušaja = 50
    pokušaj = 0
    
    while pokušaj < max_pokušaja:
        x = random.randint(0, 800 - 40)
        y = random.randint(0, 400 - 40)
        nova_pozicija = (x, y)
        
        if udaljenost_između_točaka(nova_pozicija, ulaz_pozicija) >= MIN_UDALJENOST:
            return nova_pozicija
        
        pokušaj += 1
    
    return (random.randint(0, 800 - 40), random.randint(0, 400 - 40))

def stvori_nove_portale():
    global ulaz_pozicija, izlaz_pozicija, portal
    
    izlaz_pozicija = kordinate_izlaz_portala()
    ulaz_pozicija = kordinate_ulaz_portala_sigurne(izlaz_pozicija)
    
    portal.direkcija_portala()

def reset_igre():
    global zmija, zmija_zuta, hrana, dx, dy, dx_zute, dy_zute, game_over, pobjednik, portal_timer
    pobjednik = ""
    pozicija_zmije = [(start_x - i * SEGMENT_SIRINA, start_y) for i in range(15)]
    pozicija_zmije_zute = [(start_x1 - i * SEGMENT_SIRINA, start_y1) for i in range(15)]
    zmija = Zmija(pozicija_zmije, SEGMENT_SIRINA, SEGMENT_VISINA)
    zmija_zuta = ZutaZmija(pozicija_zmije_zute, SEGMENT_SIRINA, SEGMENT_VISINA)
    try:
        hrana.postavi_poziciju(nova_pozicija_hrane_jabuke())
    except NameError:
        hrana = Hrana_jabuka(nova_pozicija_hrane_jabuke())
    dx, dy = brzina, 0
    dx_zute, dy_zute = brzina, 0
    game_over = False
    portal_timer = pygame.time.get_ticks()

    score_zute = 1
    score_zelene = 1    

def provjeri_kolizije_zmija():
    global game_over, pobjednik, score_zute, score_zelene


    if zmija.pozicija[0] in zmija_zuta.pozicija[1:]:
        duljina_zute = len(zmija_zuta.pozicija)
        duljina_zelene = len(zmija.pozicija)
        
        if duljina_zelene > duljina_zute:
            nova_duljina = duljina_zelene - duljina_zute
            zmija.pozicija = zmija.pozicija[:nova_duljina]
            zmija.smjerovi = zmija.smjerovi[:nova_duljina]
            score_zelene = score_zelene - score_zute
        else:
            game_over = True
            pobjednik = "ČESTITAMO! Žuta zmija je pobjedila!"
            score_zelene = -1

    if score_zelene >= 15:
        game_over = True
        pobjednik = "ČESTITAMO! Zelena zmija je pobjedila!"

    if score_zute >= 15:
        game_over = True
        pobjednik = "ČESTITAMO! Žuta zmija je pobjedila!"

    if zmija_zuta.pozicija[0] in zmija.pozicija[1:]:
        duljina_zelene = len(zmija.pozicija)
        duljina_zute = len(zmija_zuta.pozicija)

        if duljina_zute > duljina_zelene:
            nova_duljina = duljina_zute - duljina_zelene
            score_zute = score_zute - score_zelene
            zmija_zuta.pozicija = zmija_zuta.pozicija[:nova_duljina]
            zmija_zuta.smjerovi = zmija_zuta.smjerovi[:nova_duljina]
        else:
            game_over = True
            pobjednik = "ČESTITAMO! Zelena zmija je pobjedila!"
            score_zute = -1

def kolizija_zmije_i_portala():
    global zmija, zmija_zuta, ulaz_pozicija, izlaz_pozicija, portal_brojac, dx, dy, dx_zute, dy_zute, portal, portal_timer

    teleport = False

    glava_zmije = pygame.Rect(zmija.pozicija[0][0], zmija.pozicija[0][1], SEGMENT_SIRINA, SEGMENT_VISINA)
    glava_zmije_zute = pygame.Rect(zmija_zuta.pozicija[0][0], zmija_zuta.pozicija[0][1], SEGMENT_SIRINA, SEGMENT_VISINA)
    ulaz = pygame.Rect(ulaz_pozicija[0], ulaz_pozicija[1], 30, 30)
    
    if glava_zmije.colliderect(ulaz):
        if (portal.smjer_ulaza == "gore" and dy < 0) or \
           (portal.smjer_ulaza == "dolje" and dy > 0) or \
           (portal.smjer_ulaza == "lijevo" and dx < 0) or \
           (portal.smjer_ulaza == "desno" and dx > 0):
            zmija.pozicija[0] = izlaz_pozicija
            teleport = True

    if glava_zmije_zute.colliderect(ulaz):
        if (portal.smjer_ulaza == "gore" and dy_zute < 0) or \
           (portal.smjer_ulaza == "dolje" and dy_zute > 0) or \
           (portal.smjer_ulaza == "lijevo" and dx_zute < 0) or \
           (portal.smjer_ulaza == "desno" and dx_zute > 0):
            zmija_zuta.pozicija[0] = izlaz_pozicija
            teleport = True

    if teleport:
        portal_brojac += 1
        if portal_brojac >= 3:
            portal_brojac = 0
            stvori_nove_portale()
            portal_timer = pygame.time.get_ticks()

def main():
    global zmija, zmija_zuta, hrana, dx, dy, dx_zute, dy_zute, game_over, pobjednik, ulaz_pozicija, izlaz_pozicija, portal, portal_timer, score_zelene, score_zute

    pygame.init()
    pygame.display.set_caption("Zmija 1v1")
    zaslon = pygame.display.set_mode((800, 400))
    sat = pygame.time.Clock()

    dno_pozadina = pygame.image.load(get_asset_path(r"assets\slike\pozadina.png"))
    skalirana_slika = pygame.transform.scale(dno_pozadina, (800, 400))
    font = pygame.font.SysFont(None, 60)

    font_zelene = pygame.font.SysFont(None, 40)

    font_zute = pygame.font.SysFont(None, 40)

    mali_font = pygame.font.SysFont(None, 30)
    menu_font = pygame.font.SysFont("arial", 40)
    menu = Menu(zaslon, menu_font)
    menu.active = True

    sirina_ekrana = zaslon.get_width()
    visina_ekrana = zaslon.get_height()

    portal = Portal(30, 30)
    portal.direkcija_portala()

    izlaz_pozicija = kordinate_izlaz_portala()
    ulaz_pozicija = kordinate_ulaz_portala_sigurne(izlaz_pozicija)
    
    portal_timer = pygame.time.get_ticks()

    reset_igre()

    while True:
        for event in pygame.event.get():
            menu.handle_event(event, reset_callback=reset_igre)
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if game_over:
                score_zute = 1
                score_zelene = 1
            if not game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w and dy == 0:
                    dx, dy = 0, -brzina
                elif event.key == pygame.K_s and dy == 0:
                    dx, dy = 0, brzina
                elif event.key == pygame.K_d and dx == 0:
                    dx, dy = brzina, 0
                elif event.key == pygame.K_a and dx == 0:
                    dx, dy = -brzina, 0
                elif event.key == pygame.K_UP and dy_zute == 0:
                    dx_zute, dy_zute = 0, -brzina
                elif event.key == pygame.K_DOWN and dy_zute == 0:
                    dx_zute, dy_zute = 0, brzina
                elif event.key == pygame.K_RIGHT and dx_zute == 0:
                    dx_zute, dy_zute = brzina, 0
                elif event.key == pygame.K_LEFT and dx_zute == 0:
                    dx_zute, dy_zute = -brzina, 0
            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    reset_igre()
        if not game_over and not menu.active:
            zaslon.blit(skalirana_slika, (0, 0))
            zmija.pomakni(dx, dy)
            zmija_zuta.pomakni(dx_zute, dy_zute)
            glava_x, glava_y = zmija.pozicija[0]
            glava_zuta_x, glava_zuta_y = zmija_zuta.pozicija[0]
            glava_x = glava_x % sirina_ekrana
            glava_y = glava_y % visina_ekrana
            glava_zuta_x = glava_zuta_x % sirina_ekrana
            glava_zuta_y = glava_zuta_y % visina_ekrana

            glava_x = glava_x % sirina_ekrana
            glava_y = glava_y % visina_ekrana
            zmija.pozicija[0] = (glava_x, glava_y)

            glava_zuta_x = glava_zuta_x % sirina_ekrana
            glava_zuta_y = glava_zuta_y % visina_ekrana
            zmija_zuta.pozicija[0] = (glava_zuta_x, glava_zuta_y)


            kolizija_zmije_i_portala()
            
            trenutno_vrijeme = pygame.time.get_ticks()
            if trenutno_vrijeme - portal_timer >= PORTAL_INTERVAL:
                stvori_nove_portale()
                portal_timer = trenutno_vrijeme

            tekst_pozadine_zutog_scora = font_zute.render(str(score_zute), True, ZUTA)
            tekst_pozadine_zelene_scora = font_zelene.render(str(score_zelene), True, ZELENA)

            zaslon.blit(tekst_pozadine_zutog_scora, (770, 10))
            zaslon.blit(tekst_pozadine_zelene_scora, (10, 10))

            glava_rect = pygame.Rect(zmija.pozicija[0][0], zmija.pozicija[0][1], SEGMENT_SIRINA, SEGMENT_VISINA)
            glava_rect1 = pygame.Rect(zmija_zuta.pozicija[0][0], zmija_zuta.pozicija[0][1], SEGMENT_SIRINA, SEGMENT_VISINA)
            hrana_rect = hrana.rect

            if zmija.game_over(zmija, zmija.pozicija):
                game_over = True
                pobjednik = "ČESTITAMO! Žuta zmija je pobjedila!"

            if zmija_zuta.game_over(zmija_zuta, zmija_zuta.pozicija):
                game_over = True
                pobjednik = "ČESTITAMO! Zelena zmija je pobjedila!"

            if glava_rect.colliderect(hrana_rect):
                zmija.rast_zmije(30)
                score_zelene += 1
                hrana.postavi_poziciju(nova_pozicija_hrane_jabuke())

            if glava_rect1.colliderect(hrana_rect):
                zmija_zuta.rast_zmije(30)
                score_zute += 1
                hrana.postavi_poziciju(nova_pozicija_hrane_jabuke())
                
            provjeri_kolizije_zmija()

        portal.prikaz(zaslon, ulaz_pozicija, izlaz_pozicija)
        hrana.crtaj_hranu(zaslon)
        zmija.crtaj_zmiju(zaslon)
        zmija_zuta.crtaj_zmiju(zaslon)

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

if __name__ == "__main__":
    main()