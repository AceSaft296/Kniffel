import pygame

class Player:

    def players_names(window):
        font = pygame.font.SysFont("comicsansms", 30)
        player_names = []
        aktueller_name = ""
        spieler_nummer = 1
        running = True

        while running:
            window.fill((30, 30, 30))
            text = font.render(f"Bitte Namen von Spieler {spieler_nummer} eingeben: {aktueller_name}", True, (255, 255, 255))
            window.blit(text, (100, 250))
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if event.type == pygame.KEYDOWN:#ENTER gedrückt
                    if event.key == pygame.K_RETURN:
                        player_names.append(aktueller_name)
                        aktueller_name = ""
                        spieler_nummer += 1
                        if spieler_nummer > 2:
                            running = False #BACKSPACE gedrückt
                        window.fill((0, 0, 0))
                        pygame.display.update()
                    elif event.key == pygame.K_BACKSPACE:
                        aktueller_name = aktueller_name[:-1] #Buchstaben hinzufügen
                    else:
                        aktueller_name += event.unicode

        return player_names
