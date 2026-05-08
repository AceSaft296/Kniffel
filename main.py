import pygame
import player
import scorecard
import cup
import dice

pygame.init()

window = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Kniffel-Master-3000")

names = player.Player.players_names(window)

dice.Dice.dice_board(window) #Erstellt Würfeltisch

wuerfel_1 = dice.Dice(window, 495, 245, 1) #Objekt wuerfel_1 aus Klasse dice erzeugt (Bauplan verwendet)
wuerfel_2 = dice.Dice(window, 465, 300, 3)
wuerfel_3 = dice.Dice(window, 555, 245, 2)
wuerfel_4 = dice.Dice(window, 522, 300, 3)
wuerfel_5 = dice.Dice(window, 578, 300, 6)
wuerfels = [wuerfel_1, wuerfel_2, wuerfel_3, wuerfel_4, wuerfel_5]

scoreboard = scorecard.Score(window, 0, 0,)
button = scoreboard.button(window, 500, 500)

font = pygame.font.SysFont("comicsansms", 20, bold=True) #Schrift auf den Würfeln

running = True

scoreboard_0 = scorecard.Score(window, 0, 0)
scoreboard_1  = scoreboard_0.scoreboard(window, 50, 40, "Einser")
scoreboard_2  = scoreboard_0.scoreboard(window, 50, 80, "Zweier")
scoreboard_3  = scoreboard_0.scoreboard(window, 50, 120, "Dreier")
scoreboard_4  = scoreboard_0.scoreboard(window, 50, 160, "Vierer")
scoreboard_5  = scoreboard_0.scoreboard(window, 50, 200, "Fünfer")
scoreboard_6  = scoreboard_0.scoreboard(window, 50, 240, "Sechser")
scoreboard_7  = scoreboard_0.scoreboard(window, 50, 280, "Dreierpasch")
scoreboard_8  = scoreboard_0.scoreboard(window, 50, 320, "Viererpasch")
scoreboard_9  = scoreboard_0.scoreboard(window, 50, 360, "Full House")
scoreboard_10 = scoreboard_0.scoreboard(window, 50, 400, "Kleine Straße")
scoreboard_11 = scoreboard_0.scoreboard(window, 50, 440, "Große Straße")
scoreboard_12 = scoreboard_0.scoreboard(window, 50, 480, "KNIFFEL")
scoreboard_13 = scoreboard_0.scoreboard(window, 50, 520, "Chance")

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
            if event.type == pygame.QUIT:
                running = False

    pygame.display.update()

pygame.quit()