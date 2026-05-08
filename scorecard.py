import pygame

class Score:
    def __init__(self, window, x, y):
        self.x = x
        self.y = y
        self.rect = pygame.draw.rect(window, "grey",( x, y, 250, 600))

    def button(self, window, x, y):
        self.rect = pygame.draw.rect(window, "blue",( x, y, 120, 30))

    def scoreboard(self, window, x, y, value):
        self.rect = pygame.draw.rect(window, "white",( x, y, 150, 30))

        self.value = value
        font = pygame.font.SysFont("comicsansms", 20, bold=True)
        text = font.render(str(self.value), True, (0, 0, 0))
        window.blit(text, (x + 12, y + 8))
