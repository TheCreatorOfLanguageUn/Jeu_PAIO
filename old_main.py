### Code source du jeu PAIO ###


## Bibliothèques ##
from math import hypot
import pygame
import pygame_gui
from random import randint
#from gui_mon_jeu import *

# Taille de la fenêtre
LARGEUR = 1280
HAUTEUR = 720

#manager = pygame_gui.UIManager((LARGEUR, HAUTEUR))
#charger_theme(manager)
#hud = creer_hud(manager, contexte=globals())

#evenement_hud(hud, event)

#maj_hud(hud, dt)


## Fonctions
# Fonction d'importation d'images
def load_image(img_name: str) -> pygame.Surface:
    try:
        loaded_img = pygame.image.load(img_name).convert_alpha()
        return loaded_img
    except pygame.error as e:
        print(f"Impossible de charger l'image : {e}")
        return pygame.Surface((40, 40))

# Fonction de lecture de musiques
def play_music(mus_path: str, loop: bool):
    pygame.mixer.music.stop()
    pygame.mixer.music.load(mus_path)
    if loop:
        pygame.mixer.music.play(-1)
    else:
        pygame.mixer.music.play(0)

# Fonction de lecture d'effets sonores
def play_sound(snd_path: str):
    sound = pygame.mixer.Sound(snd_path)
    sound.play()


# Fonction mesurant la distance entre deux objets
def distance(o_1: list, o_2: list) -> float:
    return hypot(o_2[0]-o_1[0], o_2[1]-o_1[1])


## Classes
## ATTENTION! Toute variable définie dedans sans "self" pourrait être corrigée bientôt!
# Définition d'un objet rectangle (bientôt déprécié)
class Object:

    def __init__(self, x: list, size: list):
        self.x = x
        self.v = [0, 0]
        self.size = size
        self.render = pygame.Rect(x[0]-size[0]/2,
            x[1]-size[1]/2, size[0], size[1])

    def update(self):
        self.render = pygame.Rect(self.x[0]-self.size[0]/2,
            self.x[1]-self.size[1]/2, self.size[0], self.size[1])

    def collide(self, thing) -> bool:
        if thing.x[1]+self.size[1] <= self.x[1]+self.size[1]/2 and thing.x[1]+self.size[1] >= self.x[1]-self.size[1]/2:
            if thing.x[0]+self.size[0] <= self.x[0]+self.size[0]/2  and thing.x[0]+self.size[0] >= self.x[0]-self.size[0]/2:
                return True
        return False


# Définition d'un objet triangle (bientôt déprécié)
class Thing:
    def __init__(self, origin: list):
        self.v = [0, 0]
        self.color = (0, 0, 0)
        self.points = [[0, 0], [0, 0], [0, 0]]
        self.points[0] = origin
        self.points[1] = [origin[0]+10, origin[1]]
        self.points[2] = [origin[0]+10, origin[1]-10]

    def update(self):
        self.points[1] = [self.points[0][0]+10, self.points[0][1]]
        self.points[2] = [self.points[0][0]+10, self.points[0][1]-10]


# Définition d'un objet image
class ImgObject(Object):

    def __init__(self, x: list, image_name: str):
        self.flipped = False
        self.image = load_image(image_name)
        super().__init__(x, self.image.get_size())

    def update(self):
        super().update()

    def flip_image(self, horiz_or_ver: bool):
        self.image = pygame.transform.flip(self.image, not horiz_or_ver, horiz_or_ver)
        self.flipped = not self.flipped

# Définition d'une plateforme
class Platform(Object):
    def __init__(self, x: list, size: list):
        super().__init__(x, size)

    def update(self):
        super().update()

    # Fonction de détection d'un objet sur la plateforme correspondante
    def on_platform(self, thing: Object) -> bool:
        if self.x[1]-thing.x[1] <= (self.size[1]+thing.size[1])/2 and thing.x[1] <= self.x[1]-self.size[1]/2:
            if thing.x[0] <= self.x[0]+self.size[0]/2  and thing.x[0] >= self.x[0]-self.size[0]/2:
                return True
        return False


# Définition d'un écran
class Screen:
    x = [0, 0]

    def __init__(self, w: int, h: int):
        self.screen = pygame.display.set_mode((w, h))
        self.font = pygame.font.SysFont("Consolas", 30)

    def draw(self, object: Object, color: tuple):
        if abs(object.x[0]+object.size[0]/2-self.x[0]) <= self.screen.get_width() or abs(object.x[1]+object.size[1]/2-self.x[1]) <= self.screen.get_height():
            show_object = pygame.Rect(object.x[0]-object.size[0]/2-self.x[0], object.x[1]-object.size[1]/2-self.x[1], object.size[0], object.size[1])
            pygame.draw.rect(self.screen, color, show_object)

    def draw_triangle(self, object: Thing, color: tuple):
        triangle = [[object.points[0][0], object.points[0][1]], [object.points[1][0], object.points[1][1]], [object.points[2][0], object.points[2][1]]]
        center = [(object.points[0][0]+object.points[1][0]+object.points[2][0])/3, (object.points[0][1]+object.points[1][1]+object.points[2][1])/3]
        if abs(center[0]-self.x[0]) <= self.screen.get_width() or abs(center[1]-self.x[1]) <= self.screen.get_height():
            tri_points = [[triangle[0][0]-self.x[0]+10, triangle[0][1]-self.x[1]+10], [triangle[1][0]-self.x[0]+10, triangle[1][1]-self.x[1]+10], [triangle[2][0]-self.x[0]+10, triangle[2][1]-self.x[1]+10]]
            pygame.draw.polygon(self.screen, color, tri_points)

    def draw_image(self, object: ImgObject):
        if abs(object.x[0]+object.size[0]/2-self.x[0]) <= self.screen.get_width() or abs(object.x[1]+object.size[1]/2-self.x[1]) <= self.screen.get_height():
            show_object = pygame.Rect(object.x[0]-object.size[0]/2-self.x[0], object.x[1]-object.size[1]/2-self.x[1], object.size[0], object.size[1])
            self.screen.blit(object.image, show_object)

    def draw_text(self, text: str, text_pos: tuple, text_color = (128, 128, 128)):
        showed_text = self.font.render(text, True, text_color)
        self.screen.blit(showed_text, text_pos)

# Définition d'un joueur
class Player(ImgObject):
    ## Propriétés d'OSWALDO
    MAX_SPEED = 210
    Abilities = {"Jump": 1, "Walk": 1, "Swim": 0, "Run": 0, "Glide": 0, "Climb": 0}

    def __init__(self, x: list, image_name: str):
        super().__init__(x, image_name)

    def update(self):
        super().update()

    def flip_image(self, horiz_or_ver: bool):
        super().flip_image(horiz_or_ver)

    def can_take(self, thing: Thing) -> bool:
        if thing.points[0][1] <= self.x[1]+self.size[1]/2 and thing.points[0][1] >= self.x[1]-self.size[1]/2:
            if thing.points[0][0] <= self.x[0]+self.size[0]/2  and thing.points[0][0] >= self.x[0]-self.size[0]/2:
                return True
        return False


## Variables
score = 0
platform_i = 0
level = 1
game_state = "MENU"
playing = True
finish = False

# Grandeurs physiques
start_point = [-320, 680] # Unité: 'px'
FPS = 200 # Unité: 's-1'
GRAVITY = 90 # Unité: 'px.s-2'
CYCLE_TIME = 30 # Unité: 's'
TIME_OFFSET = 0 # Unité: 'ms'

# Couleurs
GREEN = (0, 192, 0)
LEAF = (0, 208, 0)
BROWN = (128, 64, 32)
WHITE = (192, 192, 192)
RED = (192, 0, 0)
YELLOW = (192, 192, 0)
BLUE = (0, 0, 192)
GOLD = (198, 208, 32)
PURPLE = (100, 0, 255)

# Initialisation du rendu graphique
pygame.init()
pygame.display.set_caption("PAIO")
Camera = Screen(LARGEUR, HAUTEUR)
timer = pygame.time.Clock()
play_music("musics/MainTheme.mp3", True)

## Définition des entités
Oswaldo = Player(start_point.copy(), "images/Oswaldo.png")
Platforms = []
Exits = []
Money = []
mi = 0

## Lecture d'un fichier texte contenant le niveau
def reading_old_format(filename: str):
    file = open(filename)
    index = 0
    type = 0
    platform = Platform([0, 0], [0, 0])
    thing = Thing([0, 0])
    exit = Object([0, 0], [20, 20])
    for line in file:
        for word in line.split():
            if index == 0 and word == "Platform":
                type = 1
            elif index == 0 and word == "Thing":
                type = 2
            elif index == 0 and word == "Exit":
                type = 3
            elif index == 0 and word == "Start":
                type = 4
            if type == 1:
                if index == 1:
                    platform.x[0] = int(word)
                elif index == 2:
                    platform.x[1] = int(word)
                elif index == 3:
                    platform.size[0] = int(word)
                elif index == 4:
                    platform.size[1] = int(word)
                    Platforms.append(platform)
                    platform = Platform([0, 0], [0, 0])
                    index = -1
                    type = 0
            elif type == 2:
                if index == 1:
                    thing.points[0][0] = int(word)
                elif index == 2:
                    thing.points[0][1] = int(word)
                    thing.update()
                    Money.append(thing)
                    thing = Thing([0, 0])
                    index = -1
                    type = 0
            elif type == 3:
                if index == 1:
                    exit.x[0] = int(word)
                elif index == 2:
                    exit.x[1] = int(word)
                    Exits.append(exit)
                    exit = Object([0, 0], [20, 20])
                    index = -1
                    type = 0
            elif type == 4:
                if index == 1:
                    start_point[0] = int(word)
                elif index == 2:
                    start_point[1] = int(word)
                    index = -1
                    type = 0
            index += 1

## JEU ASSUMANT QUE LA TERRE EST PLATE (C'EST VRAI EN PLUS!)##
while playing:
    Camera.screen.fill("black")
    # Vérification de l'état du jeu
    if game_state == "MENU":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                playing = False
                break
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                game_state = "GAME"
                reading_old_format("levels\\"+str(level)+".txt")
                finish = False
                break
        Camera.draw_text("Appuyez sur Entrée", (Camera.screen.get_width()/2, Camera.screen.get_height()/2), WHITE)
        Camera.draw_text("Oswaldo", (640, 0), BROWN)
        if finish:
            Camera.draw_text("You finished Level "+str(level-1)+"!", (640, 200), PURPLE)
        pygame.display.flip()
        timer.tick(FPS)
        TIME_OFFSET = pygame.time.get_ticks()
        continue
    elif game_state == "GAME":
        pass
    elif game_state == "UPGRADE":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                playing = False
                break
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                game_state = "GAME"
                break
        Camera.draw_text("Appuyez sur Entrée", (900, 600), WHITE)
        Camera.draw_text("Oswaldo - Arbre de compétences", (440, 0), BROWN)
        Camera.draw_text("Niveau de saut: "+str(Oswaldo.Abilities["Jump"]), (500, 200), BLUE)
        Camera.draw_text("Niveau de marche: "+str(Oswaldo.Abilities["Walk"]), (500, 260), BLUE)
        Camera.draw_text("Niveau de nage: "+str(Oswaldo.Abilities["Swim"]), (500, 320), BLUE)
        Camera.draw_text("Niveau de course: "+str(Oswaldo.Abilities["Run"]), (500, 380), BLUE)
        Camera.draw_text("Niveau de vol plané: "+str(Oswaldo.Abilities["Glide"]), (500, 440), BLUE)
        Camera.draw_text("Niveau d'escalade: "+str(Oswaldo.Abilities["Climb"]), (500, 500), BLUE)
        Camera.draw_text("Score: "+str(int(score)), (100, 600), GOLD)
        pygame.display.flip()
        timer.tick(FPS)
        TIME_OFFSET = pygame.time.get_ticks()
        continue
    else:
        break

    # Gestion des la gravité, des collisions et des déplacements
    for k in range(len(Platforms)):
        if Platforms[k].on_platform(Oswaldo) and not Oswaldo.v[1] < 0:
            Oswaldo.v[1] = 0
            Oswaldo.x[1] = Platforms[k].x[1]-(Platforms[k].size[1]+Oswaldo.size[1])/2
            platform_i = k
            break
        elif not Platforms[k].on_platform(Oswaldo) or (Platforms[k].on_platform(Oswaldo) and Oswaldo.v[1] < 0) and k == len(Platforms)-1:
            # La vitesse est limitée
            Oswaldo.v[1] = max(min(Oswaldo.v[1]+GRAVITY/timer.get_fps(), Oswaldo.MAX_SPEED), -Oswaldo.MAX_SPEED)
            Oswaldo.x[1] += Oswaldo.v[1]/timer.get_fps()
    Oswaldo.x[0] += Oswaldo.v[0]/timer.get_fps()
    if Oswaldo.v[0] > 0 and Oswaldo.x[0] > start_point[0]:
        score += abs(Oswaldo.v[0]/timer.get_fps()/25)


    # Gestion du clavier
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            playing = False
            break
        if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
            Oswaldo.v[0] = -Oswaldo.MAX_SPEED
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
            Oswaldo.v[0] = Oswaldo.MAX_SPEED
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and Platforms[platform_i].on_platform(Oswaldo):
            Oswaldo.v[1] = -Oswaldo.MAX_SPEED
            play_sound("sounds/Jump.wav")
        elif event.type == pygame.KEYUP and event.key in (pygame.K_LEFT, pygame.K_RIGHT):
            Oswaldo.v[0] = 0

    # Mise à jour du rendu d'Oswaldo
    if (Oswaldo.v[0] > 0 and not Oswaldo.flipped) or (Oswaldo.v[0] < 0 and Oswaldo.flipped):
        Oswaldo.flip_image(False)
    Oswaldo.update()

    # Transformation des collectibles en points alimentant le score
    while mi < len(Money) and len(Money) > 0:
        if Oswaldo.can_take(Money[mi]):
            Money.pop(mi)
            score += 10
            mi = 0
            if len(Money) == 0:
                break
        else:
            mi += 1
    mi = 0


    # Rendu final (dessiner le texte après le reste)
    Camera.x[0] = Oswaldo.x[0]-Camera.screen.get_width()/2
    Camera.x[1] = Oswaldo.x[1]-Camera.screen.get_height()/2
    for n in range(len(Platforms)):
        Camera.draw(Platforms[n], BROWN)
    for n in range(len(Money)):
        Camera.draw_triangle(Money[n], LEAF)
    for n in range(len(Exits)):
        Camera.draw(Exits[n], PURPLE)
    Camera.draw_image(Oswaldo)
    Camera.draw_text("X: "+str(int(Oswaldo.x[0]))+" Y: "+str(int(Oswaldo.x[1])), (0, 600), RED)
    Camera.draw_text("Temps: "+str(CYCLE_TIME-(int((pygame.time.get_ticks()-TIME_OFFSET)/1000)%CYCLE_TIME)), (300, 600), GREEN)
    Camera.draw_text("Score: "+str(int(score)), (900, 600), YELLOW)
    Camera.draw_text("Oswaldo", (640, 0), WHITE)
    pygame.display.flip()

    # Cas où l'on termine le niveau
    for out in Exits:
        if out.collide(Oswaldo):
            game_state = "MENU"
            Oswaldo.x = start_point.copy()
            Oswaldo.v = [0, 0]
            TIME_OFFSET = pygame.time.get_ticks()
            Platforms.clear()
            Money.clear()
            Exits.clear()
            level += 1
            GRAVITY -= 20
            finish = True

    # Gestion du temps
    if int((pygame.time.get_ticks()-TIME_OFFSET)/1000) == CYCLE_TIME:
        game_state = "UPGRADE"
        Oswaldo.x = start_point.copy()
        Oswaldo.v = [0, 0]
        TIME_OFFSET = pygame.time.get_ticks()
    timer.tick(FPS)

# Fin du jeu
pygame.quit()
