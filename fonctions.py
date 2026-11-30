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

# Fonction de lecture de musiques
def play_music(mus_path: str, loop: bool):
    pygame.mixer.music.stop()
    pygame.mixer.music.load(mus_path)
    if loop:
        pygame.mixer.music.play(-1)
    else:
        pygame.mixer.music.play(0)

# Fonction de lecture d'effets sonoreds
def play_sound(snd_path: str):
    sound = pygame.mixer.Sound(snd_path)
    sound.play()


# Fonction liée à la distance entre deux objets
def distance(o_1: list, o_2: list) -> float:
    return ((o_2[0]-o_1[0])**2+(o_2[1]-o_1[1])**2)**(1/2)

# Fonction liée à la distance entre deux objets et la vélocité du premier
def expected_distance(o_1: list, o_2: list, v: list) -> float:
    return ((o_2[0]-o_1[0])**2+(o_2[1]-o_1[1])**2)**(1/2)