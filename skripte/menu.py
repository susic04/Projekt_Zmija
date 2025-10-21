import pygame
import sys

#stvaranje klase za Meni za lakse importovanje
class Menu:
    def __init__(self, screen, font):
        self.screen = screen
        self.font = font
        self.active = False
        
        self.screen_width, self.screen_height = self.screen.get_size()

        
        self.menu_width = 300
        self.menu_height = 300

       
        self.menu_x = (self.screen_width - self.menu_width) // 2
        self.menu_y = (self.screen_height - self.menu_height) // 2

       #Podesavanje izgleda dugmadi
        self.button_width = 140
        self.button_height = 50
        spacing = 70
        
 #podesavanje za dugme "RESUME"
        self.resume_rect = pygame.Rect(
            self.menu_x + (self.menu_width - self.button_width) // 2,
            self.menu_y + 60,
            self.button_width,
            self.button_height,
        )
        
        
    #Podesavanje za dugme "RESET"
        self.reset_rect = pygame.Rect(
            self.menu_x + (self.menu_width - self.button_width) // 2,
            self.resume_rect.y + spacing,
            self.button_width,
            self.button_height,
        )
        
    #Podesavanje za dugme "Quit"    
        self.quit_rect = pygame.Rect(
            self.menu_x + (self.menu_width - self.button_width) // 2,
            self.reset_rect.y + spacing,
            self.button_width,
            self.button_height,
        )
#Iscrtavanje dugmeta unutar Menu
    def draw_button(self, rect, text):
        pygame.draw.rect(self.screen, "lightgray", rect, 0, 7)
        pygame.draw.rect(self.screen, "darkgray", rect, 3, 7)
        text_surface = self.font.render(text, True, "black")
        text_rect = text_surface.get_rect(center=rect.center)
        self.screen.blit(text_surface, text_rect)
#iscrtavanje Menu-a
    def draw(self):
        pygame.draw.rect(self.screen,(50,50,50), [self.menu_x, self.menu_y, self.menu_width, self.menu_height])
        self.draw_button(self.resume_rect, "PLAY")
        self.draw_button(self.reset_rect, "RESET")
        self.draw_button(self.quit_rect, "QUIT")
        

#Kod za funkcijonalnost dugmeta
    def handle_event(self, event, reset_callback=None):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.active = not self.active

        elif event.type == pygame.MOUSEBUTTONDOWN and self.active:
            mouse_pos = pygame.mouse.get_pos()
            if self.resume_rect.collidepoint(mouse_pos):
                # Close menu and resume game
                self.active = False
            elif self.reset_rect.collidepoint(mouse_pos):
                if reset_callback:
                    reset_callback()
                self.active = False
            elif self.quit_rect.collidepoint(mouse_pos):
                pygame.quit()
                sys.exit()

