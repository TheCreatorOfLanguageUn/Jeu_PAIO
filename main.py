### Code source du jeu PAIO ###



## Bibliothèques ##
import pygame



## Fonctions
# Fonction d'importation d'images
def load_image(img_name: str):
    try:
        loaded_img = pygame.image.load(img_name).convert_alpha()
        return loaded_img
    except pygame.error as e:
        print(f"Impossible de charger l'image : {e}")
        return pygame.Surface((40, 40))

#Fonction de lecture de sons
def play_music(mus_path: str, loop: bool):
    pygame.mixer.music.stop()
    pygame.mixer.music.load(mus_path)
    if loop:
        pygame.mixer.music.play(-1)
    else:
        pygame.mixer.music.play(0)

def play_sound(snd_path: str):
    sound = pygame.mixer.Sound(snd_path)
    sound.play()


## Classes
# Définition d'un objet rectangle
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

# Définition d'un objet image
class ImgObject(Object):
    flipped = False

    def __init__(self, x: list, image_name: str):
        self.image = load_image(image_name)
        super().__init__(x, self.image.get_size())

    def update(self):
        super().update()

    def flip_image(self, horiz_or_ver: bool):
        self.image = pygame.transform.flip(self.image, not horiz_or_ver, horiz_or_ver)
        self.flipped = not self.flipped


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

    def draw_image(self, object: ImgObject):
        if abs(object.x[0]+object.size[0]/2-self.x[0]) <= self.screen.get_width() or abs(object.x[1]+object.size[1]/2-self.x[1]) <= self.screen.get_height():
            show_object = pygame.Rect(object.x[0]-object.size[0]/2-self.x[0], object.x[1]-object.size[1]/2-self.x[1], object.size[0], object.size[1])
            self.screen.blit(object.image, show_object)

    def draw_text(self, text: str, text_pos: tuple, text_color = (128, 128, 128)):
        showed_text = self.font.render(text, True, text_color)
        self.screen.blit(showed_text, text_pos)



## Variables
# Couleurs
GREEN = (0, 192, 0)
BROWN = (128, 64, 32)
RED = (192, 0, 0)

# Endroit d'apparition
START_POINT = [0, 700]

# Objets principaux
Ground = Object([640, 710], [1280, 20])

# Initialisation du rendu graphique
pygame.init()
pygame.display.set_caption("PAIO")
Camera = Screen(1280, 720)
Oswaldo = ImgObject(START_POINT.copy(), "images/Oswaldo.png")
playing = True
timer = pygame.time.Clock()
play_music("musics\\MainTheme.mp3", True)



## JEU ASSUMANT QUE LA TERRE EST PLATE ##
while playing:

    # Gestion des collisions
    if Ground.x[1]-Oswaldo.x[1] <= (Ground.size[1]+Oswaldo.size[1])/2 and Oswaldo.x[1] <= Ground.x[1]-Ground.size[1]/2 and Oswaldo.x[1] <= Ground.x[1]+Ground.size[1]/2 and Oswaldo.x[0] <= Ground.x[0]+Ground.size[0]/2  and Oswaldo.x[0] >= Ground.x[0]-Ground.size[0]/2:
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
