### Code source du jeu PAIO ###
import pygame

# Couleurs
GREEN = (0, 192, 0)
BROWN = (128, 64, 32)


# Définition d'un objet dessiné
class Object:
    x = [0, 0]
    v = [0, 0]
    size = [0, 0]

    render = pygame.Rect(x[0]-size[0]/2, x[1]-size[1]/2, size[0], size[1])

    def __init__(self, x: list, size: list) :
        self.x = x
        self.size = size
        self.render = pygame.Rect(x[0]-size[0]/2,
            x[1]-size[1]/2, size[0], size[1])

    def update(self):
        self.render = pygame.Rect(self.x[0]-self.size[0]/2,
            self.x[1]-self.size[1]/2, self.size[0], self.size[1])


# Notre personnage !
Oswaldo = Object([640, 360], [40, 40])

#Le sol
Ground = Object([640, 710], [1280, 20])

# Initialisation du rendu graphique
pygame.init()
pygame.display.set_caption("PAIO")
screen = pygame.display.set_mode((1280, 720))
playing = True

# JEU ASSUMANT QUE LA TERRE EST PLATE #
while playing:
    if Ground.x[1]-Oswaldo.x[1] <= (Ground.size[1]+Oswaldo.size[1])/2:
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
        elif event.type == pygame.KEYUP and event.key in (pygame.K_LEFT, pygame.K_RIGHT):
            Oswaldo.v[0] = 0

    # Gestion de la gravité et des sauts
    Oswaldo.v[1] += 1/(Ground.x[1]-Oswaldo.x[1])
    Oswaldo.x[1] += Oswaldo.v[1]

    # Gestion des déplacements
    Oswaldo.x[0] += Oswaldo.v[0]

    # Mise à jour du rendu d'Oswaldo
    Oswaldo.update()

    # Rendu final
    screen.fill("black")
    pygame.draw.rect(screen, GREEN, Oswaldo.render)
    pygame.draw.rect(screen, BROWN, Ground.render)
    pygame.display.flip()

# Fin du jeu
pygame.quit()