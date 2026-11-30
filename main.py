### Code source du jeu PAIO ###

## Bibliothèques ##
import pygame

## fichiers tiers ##
from fonctions import *
from classes import *
from variables import *

# Objets principaux
Platforms = [Platform([640, 710], [1280, 20]), Platform([-320, 710], [128, 20]), Platform([200, 610], [128, 20])]
Ground = Platforms[0]
plat_i = 0

# Initialisation du rendu graphique
game_state = "MENU"
pygame.init()
pygame.display.set_caption("PAIO")
Camera = Screen(1280, 720)
playing = True
timer = pygame.time.Clock()
play_music("musics/Theme.wav", True)

## Définition d'OSWALDO
Oswaldo = Player(START_POINT.copy(), "images/Oswaldo.png")

## JEU ASSUMANT QUE LA TERRE EST PLATE (C'EST FAUX) ##
while playing:
    # Vérification de l'état du jeu
    if game_state == "MENU":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                playing = False
                break
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                game_state = "GAME"
                break
        Camera.draw_text("Appuyez sur Entrée", (Camera.screen.get_width()/2, Camera.screen.get_height()/2), WHITE)
        Camera.draw_text("Oswaldo", (640, 0), BROWN)
        pygame.display.flip()
        timer.tick(1200)
        continue
    elif game_state == "GAME":
        pass
    else:
        break

    # Vérification de la plateforme influant sur Oswaldo
    for k in range(1, len(Platforms)):
        if distance(Oswaldo.x, Platforms[plat_i].x) > distance(Oswaldo.x, Platforms[k].x) and not Platforms[plat_i].on_platform(Oswaldo):
            plat_i=k
    Ground = Platforms[plat_i]

    # Gestion des collisions
    if Ground.on_platform(Oswaldo):
        Oswaldo.v[1] = 0
        Oswaldo.x[1] = Ground.x[1]-(Ground.size[1]+Oswaldo.size[1])/2

    # Gestion du clavier
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            playing = False
            break
        if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
            Oswaldo.v[0] = -1
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
            Oswaldo.v[0] = 1
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and Oswaldo.x[1] == Ground.x[1]-(Ground.size[1]+Oswaldo.size[1])/2:
            Oswaldo.v[1] = -2.1
            play_sound("sounds/Jump.wav")
        elif event.type == pygame.KEYUP and event.key in (pygame.K_LEFT, pygame.K_RIGHT):
            Oswaldo.v[0] = 0

    # Gestion de la gravité, des sauts et des déplacements
    Oswaldo.v[1] += 1/(Ground.x[1]-Oswaldo.x[1])
    Oswaldo.x[1] += Oswaldo.v[1]
    Oswaldo.x[0] += Oswaldo.v[0]

    # Vérification de la plateforme qui influera sur Oswaldo
    for k in range(1, len(Platforms)):
        if expected_distance(Oswaldo.x, Platforms[plat_i].x) > expected_distance(Oswaldo.x, Platforms[k].x) and not Platforms[plat_i].on_platform(Oswaldo):
            plat_i=k
    Ground = Platforms[plat_i]

    # Gestion de la prochaine collision

    # Mise à jour du rendu d'Oswaldo
    if (Oswaldo.v[0] > 0 and not Oswaldo.flipped) or (Oswaldo.v[0] < 0 and Oswaldo.flipped):
        Oswaldo.flip_image(False)
    Oswaldo.update()

    # Rendu final (dessiner le texte après le reste)
    Camera.screen.fill("black")
    Camera.x[0] = Oswaldo.x[0]-Camera.screen.get_width()/2
    Camera.x[1] = Oswaldo.x[1]-Camera.screen.get_height()/2
    Camera.draw_image(Oswaldo)
    Camera.draw(Ground, BROWN)
    Camera.draw_text("X: "+str(int(Oswaldo.x[0]))+" Y: "+str(int(Oswaldo.x[1])), (0, 600), RED)
    Camera.draw_text("Temps: "+str(int(21-(pygame.time.get_ticks()%(1050*20))/1050)), (900, 600), GREEN)
    Camera.draw_text("Oswaldo", (640, 0), BROWN)
    pygame.display.flip()

    # Gestion du temps
    if pygame.time.get_ticks()%(1050*20) <= 1:
        Oswaldo.x = START_POINT.copy()
        Oswaldo.v = [0, 0]
    timer.tick(1200)

# Fin du jeu
pygame.quit()
