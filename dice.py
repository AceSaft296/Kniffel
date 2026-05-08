import pygame

class Dice:
    def __init__(self, window, x, y, value):
        self.x = x
        self.y = y
        self.value = value
        self.rect = pygame.draw.rect(window, "white",( x, y, 40,40))

        font = pygame.font.SysFont("comicsansms", 20, bold=True)
        text = font.render(str(self.value), True, (0, 0, 0))
        window.blit(text, (x + 12, y + 8))
    
    def dice_board(window):
        pygame.draw.circle(window, (0, 100, 0), (550, 300), 120)