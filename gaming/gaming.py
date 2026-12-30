from pickle import TRUE

import pygame #menyiapkan modul pygame
from pygame.locals import * #menyiapkan modul pygame.locals
from sys import exit #menyiapkan modul exit
from pathlib import Path
from images import * #menyiapkan modul images

WIDTH, HEIGHT = 1440, 800
padding = 20
BASE_DIR = Path(__file__).resolve().parent.parent
player_walk_width = 52
player_walk_height = 52

screen = pygame.display.set_mode((WIDTH, HEIGHT)) #set ukuran window
pygame.init() #always need to initialize pygame 
window = pygame.display.set_mode((WIDTH, HEIGHT))#measuring window size 
pygame.display.set_caption("game in dreamcore") #set caption for the window
clock = pygame.time.Clock() #perform bikin stabil
font = pygame.font.Font(None, 30)  # Set the font and size for the text

def load_fullscreen(path):
    img = pygame.image.load(BASE_DIR / path).convert()
    scale = max(WIDTH / img.get_width(), HEIGHT / img.get_height())
    new_width = round(img.get_width() * scale)
    new_height = round(img.get_height() * scale)
    img = pygame.transform.scale(img, (new_width, new_height))
    x = (new_width - WIDTH) // 2
    y = (new_height - HEIGHT) // 2
    return img.subsurface((x, y, WIDTH, HEIGHT))

#background_image = pygame.transform.scale(pygame.image.load("gaming/images/park.jpeg"), (WIDTH, HEIGHT))  # Load the background image   
background = load_fullscreen("gaming/images/park.jpeg")  # Load the background image
forest_animal = load_fullscreen("gaming/images/forest_animal.png.jpeg")  # Load the forest background
street_afternoon = load_fullscreen("gaming/images/afternoon_street.png.jpeg")  # Load the street afternoon background
girl = load_fullscreen("gaming/images/girl.png.jpeg")
afternoon_street = load_fullscreen("gaming/images/streetafternoon.png.jpeg")  # Load the afternoon street background
street = load_fullscreen("gaming/images/street.png.jpeg")  # Load the street background
final_background = load_fullscreen("gaming/images/final_piece.png.jpeg")

def load_character(path, height):
    img = pygame.image.load(BASE_DIR / path).convert_alpha()
    width = round(img.get_width() * height / img.get_height())
    return pygame.transform.scale(img, (width, height))

fairy = load_character("gaming/images/fairy_Godmother.png", 700)  # Load the fairy character image
girl_character = load_character("gaming/images/The_girl.png", 150)  # Load the girl character image

def draw_text_box(text):

    box_width = WIDTH - 70
    box_height = 120

    box_rect = pygame.Rect(
        40,
        HEIGHT - box_height - 40,
        box_width,
        box_height
    )

    # Draw dialogue box
    pygame.draw.rect(
        window,
        (0, 0, 0),
        box_rect,
        border_radius=20
    )

    # Wrap text into multiple lines
    words = text.split()
    lines = []
    current_line = ""

    max_width = box_width - padding * 2

    for word in words:
        test_line = current_line + word + " "

        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line.strip())
            current_line = word + " "

    if current_line:
        lines.append(current_line.strip())

    # Display text
    y = box_rect.y + padding

    for line in lines:
        text_surface = font.render(
            line, True, (255, 255, 255)
        )

        window.blit(
            text_surface,
            (box_rect.x + padding, y)
        )

        y += font.get_height() + 5
    
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.sprites = []
        self.sprites.append(pygame.image.load(BASE_DIR / "gaming/images/robot_walk_01.png").convert_alpha())
        self.sprites.append(pygame.image.load(BASE_DIR / "gaming/images/robot_walk_02.png").convert_alpha())
        self.sprites.append(pygame.image.load(BASE_DIR / "gaming/images/robot_walk_03.png").convert_alpha())
        self.sprites.append(pygame.image.load(BASE_DIR / "gaming/images/robot_walk_04.png").convert_alpha())
        self.sprites.append(pygame.image.load(BASE_DIR / "gaming/images/robot_walk_05.png").convert_alpha())
        self.sprites.append(pygame.image.load(BASE_DIR / "gaming/images/robot_walk_06.png").convert_alpha())
        self.sprites.append(pygame.image.load(BASE_DIR / "gaming/images/robot_walk_07.png").convert_alpha())
        self.sprites.append(pygame.image.load(BASE_DIR / "gaming/images/robot_walk_08.png").convert_alpha())
        self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]

    def update(self):
        self.current_sprite += 1
        if self.current_sprite >= len(self.sprites):
            self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]

def load_image(image_name, scale=None):
    img = pygame.image.load(BASE_DIR / image_name).convert_alpha()
    if scale:
        img = pygame.transform.scale(img, scale)
    return img

player_walk_images = [
    load_image("gaming/images/robot_walk_01.png", (player_walk_width, player_walk_height)),
    load_image("gaming/images/robot_walk_02.png", (player_walk_width, player_walk_height)),
    load_image("gaming/images/robot_walk_03.png", (player_walk_width, player_walk_height)),        
    load_image("gaming/images/robot_walk_04.png", (player_walk_width, player_walk_height)),
    load_image("gaming/images/robot_walk_05.png", (player_walk_width, player_walk_height)),
    load_image("gaming/images/robot_walk_06.png", (player_walk_width, player_walk_height)),
    load_image("gaming/images/robot_walk_07.png", (player_walk_width, player_walk_height)),
    load_image("gaming/images/robot_walk_08.png", (player_walk_width, player_walk_height)),
]

player = Player()  # Create an instance of the player sprite

def fade_to(scene):
    fade_surface = pygame.Surface((WIDTH, HEIGHT))
    fade_surface.fill((255, 255, 255))

    for a in range(0, 255, 5):
        fade_surface.set_alpha(a)
        window.blit(scene, (0, 0))
        window.blit(fade_surface, (0, 0))
        pygame.display.update()
        pygame.time.delay(10)

    screen.blit(scene, (0, 0))

    for a in range(255, 0, -5):
        fade_surface.set_alpha(a)
        window.blit(scene, (0, 0))
        window.blit(fade_surface, (0, 0))
        pygame.display.update()
        pygame.time.delay(10)

def draw_button():
    rect = pygame.Rect(WIDTH - 200, HEIGHT - 100, 150, 50)
    pygame.draw.rect(window, (0, 0, 0), rect, border_radius=10)
    text_surface = font.render("Next Scene", True, (255, 255, 255))
    window.blit(text_surface, (WIDTH - 180, HEIGHT - 85))

state = "start"
clicks = 0
key_pressed = False

running = True

def draw():
    window.blit(background, (0, 0))  # Display the first scene
    #window.blit(forest_animal, (0, 0))  # Display the forest background
    #window.blit(street, (0, 0))  # Display the street background
    #window.blit(street_afternoon, (0, 0))  # Display the street afternoon background
    #window.blit(afternoon_street, (0, 0))  # Display the afternoon street background
    #window.blit(girl, (0, 0))  # Display the girl image
    #window.blit(final_background, (0, 0))  # Display the final background
    window.blit(fairy, (370, 100))  # Display the fairy character image

while True:
    for event in pygame.event.get(): #processing event
        if event.type == pygame.QUIT: #player press x in window or device close the window
            pygame.quit()
            exit()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif state == "start":
                if event.type == pygame.MOUSEBUTTONDOWN and draw_button().collidepoint(event.pos):
                    fade_to(street)
                    state = "street"

            elif state == "street":
                if event.type == pygame.MOUSEBUTTONDOWN and draw_button().collidepoint(event.pos):
                    fade_to(girl)
                    state = "girl"

            elif state == "girl":
                if event.type == pygame.KEYDOWN and not key_pressed:
                    key_pressed = True

        if state != "start":
            keys = pygame.key.get_pressed()
            dx = 0
            if keys[pygame.K_LEFT]:
                dx -= 5
            if keys[pygame.K_RIGHT]:
                dx += 5
            player.update(dx)

    draw()
    draw_button()
    draw_text_box("knock knock!") #draw text on the window
    player_sprite = player()
    player_sprite.update() # Update the player sprite animation
    pygame.display.update() #update the display
    clock.tick(60)  # Limit the frame rate to 60 FPS
