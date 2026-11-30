import pygame
from fonctions import load_image

## Classes
# Définition d'un objet rectangle (bientôt déprécié)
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

# Définition d'une plateforme
class Platform(Object):
    def __init__(self, x: list, size):
        super().__init__(x, size)

    def update(self):
        super().update()

    # Fonction de détection d'un objet sur la plateforme correspondante
    def on_platform(self, thing: Object) -> bool:
        if self.x[1]-thing.x[1] <= (self.size[1]+thing.size[1])/2 and thing.x[1] <= self.x[1]-self.size[1]/2 and thing.x[1] <= self.x[1]+self.size[1]/2 and thing.x[0] <= self.x[0]+self.size[0]/2  and thing.x[0] >= self.x[0]-self.size[0]/2:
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

    def draw_image(self, object: ImgObject):
        if abs(object.x[0]+object.size[0]/2-self.x[0]) <= self.screen.get_width() or abs(object.x[1]+object.size[1]/2-self.x[1]) <= self.screen.get_height():
            show_object = pygame.Rect(object.x[0]-object.size[0]/2-self.x[0], object.x[1]-object.size[1]/2-self.x[1], object.size[0], object.size[1])
            self.screen.blit(object.image, show_object)

    def draw_text(self, text: str, text_pos: tuple, text_color = (128, 128, 128)):
        showed_text = self.font.render(text, True, text_color)
        self.screen.blit(showed_text, text_pos)

# Définition d'un joueur
class Player(ImgObject):
    speed = 1
    stamina = 1

    def __init__(self, x: list, image_name: str):
        super().__init__(x, image_name)

    def update(self):
        super().update()

    def flip_image(self, horiz_or_ver: bool):
        super().flip_image(horiz_or_ver)