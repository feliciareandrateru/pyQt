from cmath import rect
from email.mime import text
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
player_walk_speed = 5
player_size = 120

show_colliders = False
GROUND_Y = 630

screen = pygame.display.set_mode((WIDTH, HEIGHT)) #set ukuran window
pygame.init() #always need to initialize pygame 
window = pygame.display.set_mode((WIDTH, HEIGHT))#measuring window size 
pygame.display.set_caption("The Last Decision") #set caption for the window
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

def load_character(path, height):
    img = pygame.image.load(BASE_DIR / path).convert_alpha()
    width = round(img.get_width() * height / img.get_height())
    return pygame.transform.scale(img, (width, height))

#background_image = pygame.transform.scale(pygame.image.load("gaming/images/park.jpeg"), (WIDTH, HEIGHT))  # Load the background image   
background = load_fullscreen("gaming/images/park.jpeg")  # Load the background image
street_afternoon = load_fullscreen("gaming/images/afternoon_street.png.jpeg")  # Load the street afternoon background
afternoon_street = load_fullscreen("gaming/images/streetafternoon.png.jpeg")  # Load the afternoon street background
street = load_fullscreen("gaming/images/street.png.jpeg")  # Load the street background
forest_moon = load_fullscreen("gaming/images/forest_moon.png.jpeg")  # Load the forest moon background

fairy = load_character("gaming/images/fairy_Godmother.png", 700)  # Load the fairy character image
girl_character = load_character("gaming/images/The_girl.png", 150)  # Load the girl character image
girl_rect = girl_character.get_rect(midbottom=(1000, GROUND_Y))   # the girl's collider
together = load_character("gaming/images/robot_and_girl.png", 1024)
together = together.subsurface(together.get_bounding_rect())   # cut off empty space
together = load = pygame.transform.smoothscale(together, (round(together.get_width() * 200 / together.get_height()), 200))
together_rect = together.get_rect(midbottom=(1000, GROUND_Y))
animals = load_character("gaming/images/animals_gather.png", 100)  # Load the animals character image
animals_rect = animals.get_rect(midbottom=(1000, GROUND_Y))

#decision scenes
forest_animal = load_fullscreen("gaming/images/forest_animal.png.jpeg")  # Load the forest background
girl = load_fullscreen("gaming/images/girl.png.jpeg")
forest = load_fullscreen("gaming/images/forest.png.jpeg")  # Load the forest background

scenes = {
     "start": {"background": background, "next": "street", "battery": 20,
              "dialogue": ["Knock knock!",
                           "Fairy Godmother: little robot, you only have 20% battery left"]},
    "street": {"background": street, "next": "girl", "battery": 17,
               "dialogue": ["Robot: I should use my energy carefully, or else...",
                            "Robot: wait... is someone over there?"]},
    "girl": {"background": girl, "next": "animals", "battery": 12,
             "collider": girl_rect,
             "dialogue": ["Girl: I lost my favourite plushie... I can't find it everywhere..",
                          "Fairy Godmother: Will you keep her company?"],
             "yes": ["Robot: don't be sad... May I stay with you?",
                     "Girl: ...Thank you. I feel less alone."],
             "no": ["Robot: I'm sorry, I need to keep going."]},
    "animals": {"background": forest_animal, "next": "forest", "battery": 8,
                "collider": animals_rect,
                "dialogue": ["The animals are playing in the garden.",
                             "Fairy Godmother: Will you play with them for a while?"],
                "yes": ["Robot: Hello, little friends!",
                        "Robot: That was so fun! But I should keep going"],
                "no": ["Robot: Maybe another time, little friends... see you"]},
    "forest": {"background": forest, "next": None, "battery": 5,
               "dialogue": ["Robot: It's so dark... I feel overwhelmed",
                            "Fairy Godmother: Stay here, or keep going to the moon?"],
               "labels": {"yes": "Keep going", "no": "Stay here"},
               "yes": ["Robot: Look... the moon is so bright."],
               "no": ["Robot: I'll stop here"]},
    "end": {"background": forest_moon, "next": None, "battery": 0,
            "dialogue": []},
}

NO_BAD_ENDING = ("There is no bad ending. The choices are in our hands, and we decide what feels right for us.")
SMALL_ACT = ("You don't need unlimited power to make a difference. Sometimes, one small act of kindness is enough to change someone's world.")
ENDING_TEXT = ("Your worth isn't measured by how much energy you have, but by what you choose to do with the time you have.")
picks = {}

def draw_text_box(text):
    box_width = WIDTH - 80
    box_height = 120

    box_rect = pygame.Rect(40, HEIGHT - box_height - 30, box_width, box_height)

    # Draw dialogue box
    pygame.draw.rect(window,(0, 0, 0), box_rect, border_radius=20)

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
            if current_line:lines.append(current_line.strip())
            current_line = word + " "

    if current_line:
        lines.append(current_line.strip())

    # Display text
    y = box_rect.y + padding
    for line in lines:
        text_surface = font.render(line, True, (255, 255, 255))

        window.blit(text_surface,(box_rect.x + padding, y))
        y += font.get_height() + 5

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.sprites = [load_character(f"gaming/images/robot_walk_{i:02}.png", player_size) for i in range(1, 9)]
        self.current_sprite = 0
        self.facing_right = True
        self.facing_left = False
        self.image = self.sprites[self.current_sprite]
        self.rect = self.image.get_rect(midbottom=(150, GROUND_Y))        
    def update(self):
        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * player_walk_speed
        if dx:
            self.rect.x += dx
            self.current_sprite = (self.current_sprite + 0.2) % len(self.sprites)
        else:
            self.current_sprite = 0     
        self.image = self.sprites[int(self.current_sprite)]
        if dx < 0:
            self.image = pygame.transform.flip(self.image, True, False)
        
def fade_to(scene):
    fade_surface = pygame.Surface((WIDTH, HEIGHT))
    fade_surface.fill((255, 255, 255))

    for a in range(0, 255, 5):
        fade_surface.set_alpha(a)
        window.blit(scene, (0, 0))
        window.blit(fade_surface, (0, 0))
        pygame.display.update()
        pygame.time.delay(10)
    for a in range(255, 0, -5):
        fade_surface.set_alpha(a)
        window.blit(scene, (0, 0))
        window.blit(fade_surface, (0, 0))
        pygame.display.update()
        pygame.time.delay(10)

def draw_button():
    rect = pygame.Rect(WIDTH - 200, HEIGHT - 220, 150, 50)    
    pygame.draw.rect(window, (0, 0, 0), rect, border_radius=10)
    text_surface = font.render("Next Scene", True, (255, 255, 255))
    window.blit(text_surface, text_surface.get_rect(center=rect.center))
    return rect

def next_scene():
    global state, line_number, lines
    new_state = scenes[state]["next"]
    if new_state is None:
        return
    fade_to(scenes[new_state]["background"])
    state = new_state
    line_number = 0
    lines = list(scenes[state]["dialogue"])
    player.rect.midbottom = (150, GROUND_Y)

def make_choices():
    buttons = {}
    for answer, x in (("yes", 550), ("no", 740)):
        rect = pygame.Rect(x, HEIGHT - 220, 150, 50)
        pygame.draw.rect(window, (0, 0, 0), rect, border_radius=10)
        label = scenes[state].get("labels", {}).get(answer, answer.title())
        text_surface = font.render(label, True, (255, 255, 255))
        window.blit(text_surface, text_surface.get_rect(center=rect.center))
        buttons[answer] = rect
    return buttons

def choose(answer):
    global line_number
    picks[state] = answer == "yes"
    lines.extend(scenes[state][answer])
    line_number += 1
    if state == "forest" and answer == "yes":
        fade_to(forest_moon)

def draw():
    if state == "forest" and picks.get("forest"):
        window.blit(forest_moon, (0, 0))
    else:
        window.blit(scenes[state]["background"], (0, 0))
    if state == "start":
        window.blit(fairy, (370, 100))
    elif state == "girl" and picks.get("girl"):
        window.blit(together, together_rect)
    else:
        if state == "girl":
            window.blit(girl_character, girl_rect)
        if state == "animals":
            window.blit(animals, animals_rect)
        window.blit(player.image, player.rect)

state = "start"
line_number = 0
player = Player()
lines = list(scenes[state]["dialogue"])

while True:
    if state != "start":
        player.update()
    draw()
    draw_text_box(lines[line_number])

    button = None
    choices = {}
    if line_number == len(lines) - 1:
        if "yes" in scenes[state] and state not in picks:
            choices = make_choices()
        elif scenes[state]["next"]:
            button = draw_button()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if button and button.collidepoint(event.pos):
                next_scene()
            for answer, rect in choices.items():
                if rect.collidepoint(event.pos):
                    choose(answer)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if line_number < len(lines) - 1:
                line_number += 1

    pygame.display.update()
    clock.tick(60)
