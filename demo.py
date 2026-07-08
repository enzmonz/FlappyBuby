import pygame
from sys import exit
import random

#game variables
GAME_WIDTH = 360
GAME_HEIGHT = 640

#charac class
bird_x = GAME_WIDTH/8
bird_y = GAME_HEIGHT/2
bird_width = 44
bird_height = 38

#pipeclass
pipe_x = GAME_WIDTH
pipe_y = 0
pipe_width = 64
pipe_height = 512

class Pipe(pygame.Rect):
    def __init__(self, img):
        pygame.Rect.__init__(self, pipe_x, pipe_y, pipe_width, pipe_height)
        self.img = img
        self.passed = False

class Bird(pygame.Rect):
    def __init__(self, img):
        pygame.Rect.__init__(self, bird_x, bird_y, bird_width, bird_height)
        self.img = img

# Initialize pygame
pygame.init()
pygame.mixer.init()
window = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
pygame.display.set_caption("Flappy Mitchi")
clock = pygame.time.Clock()

#game images
background_image = pygame.image.load("flappybirdbg.png")

# CHARACTER SKINS
bird_skins = [
    pygame.transform.scale(pygame.image.load("enzbird.jpeg"), (bird_width, bird_height)),
    pygame.transform.scale(pygame.image.load("jodibirb.png"), (bird_width, bird_height)),
    pygame.transform.scale(pygame.image.load("mitzbirb.png"), (bird_width, bird_height)),
    pygame.transform.scale(pygame.image.load("valbirb.png"), (bird_width, bird_height))
]

bird_flap_sounds = [
    pygame.mixer.Sound("enzbird_flap.mp3"),
    pygame.mixer.Sound("jodibirb_flap.mp3"),
    pygame.mixer.Sound("mitzbirb_flap.mp3"),
    pygame.mixer.Sound("valbirb_flap.mp3")
]

selected_skin = 0  # default
bird = Bird(bird_skins[selected_skin])

top_pipe_image = pygame.transform.scale(pygame.image.load("mitchipipe.png"), (pipe_width, pipe_height))
bottom_pipe_image = pygame.transform.scale(pygame.image.load("bottompipe.png"), (pipe_width, pipe_height))
game_over_image = pygame.transform.scale(pygame.image.load("gameover.png"), (300, 200))

#audio
point_sound = pygame.mixer.Sound("birbsound.mp3")
go_sound = pygame.mixer.Sound("gameover.mp3")
pygame.mixer.music.load("tensbg.mp3")   
pygame.mixer.music.set_volume(0.2)       #
pygame.mixer.music.play(-1) 


pipes = []
base_velocity_x = -2
velocity_x = base_velocity_x
velocity_y = 0
gravity = 0.4
score = 0

speed_increment_factor = 0.02

game_over = False
played_game_over_sound = False
game_state = "menu"  # menu, play, game_over

def draw():
    window.blit(background_image, (0, 0))
    window.blit(bird.img, bird)

    for pipe in pipes:
        window.blit(pipe.img, pipe)

    text_font = pygame.font.SysFont("Arial", 45)
    text_render = text_font.render(str(int(score)), True, "White")
    window.blit(text_render, (10, 10))

def draw_game_over():
    window.blit(background_image, (0, 0))
    window.blit(game_over_image, (GAME_WIDTH//2 - 150, GAME_HEIGHT//2 - 100))

    text_font = pygame.font.SysFont("Arial", 35)
    text_render = text_font.render(f"Score: {int(score)}", True, "Red")
    window.blit(text_render, (GAME_WIDTH//2 - 60, GAME_HEIGHT//2 + 120))

    instr_font = pygame.font.SysFont("Arial", 25)
    restart_text = instr_font.render("Press ENTER to Restart", True, "Black")
    menu_text = instr_font.render("Press M to Change Character", True, "Purple")

    window.blit(restart_text, (60, GAME_HEIGHT//2 + 170))
    window.blit(menu_text, (50, GAME_HEIGHT//2 + 210))

def draw_menu():
    window.blit(background_image, (0, 0))

    title = pygame.font.SysFont("Arial", 50).render("Select the BIRB", True, "White")
    window.blit(title, (50, 50))

    start_x = 30
    gap = 70  

    for i, skin in enumerate(bird_skins):
        x = start_x + i * gap
        y = 250

        # Draw each skin
        window.blit(skin, (x, y))

       
        if i == selected_skin:
            pygame.draw.rect(window, "Yellow", (x-5, y-5, bird_width+10, bird_height+10), 3)

    instr_font = pygame.font.SysFont("Arial", 25)
    instr_text = instr_font.render("A / D to birbd | ENTER to play", True, "Black")
    window.blit(instr_text, (20, 550))
def move():
    global velocity_y, score, game_over, velocity_x, base_velocity_x
    bird.y += velocity_y
    velocity_y += gravity
    bird.y = max(bird.y, 0)

    if bird.y > GAME_HEIGHT:
        game_over = True
        return

    for pipe in pipes:
        pipe.x += velocity_x

        if not pipe.passed and bird.x > pipe.x + pipe.width:
            score += 0.5
            pipe.passed = True
            point_sound.play()

        if int(score) % 10 == 0 and int(score) != 0:
            velocity_x -= 0.1

        if bird.colliderect(pipe):
            game_over = True
            return
    velocity_x = base_velocity_x - (score * speed_increment_factor)

    while len(pipes) > 0 and pipes[0].x < -pipe_width:
        pipes.pop(0)

def create_pipes():
    random_pipe_y = pipe_y - pipe_height/4 - random.random()*(pipe_height/2)
    opening_space = GAME_HEIGHT / 4

    top = Pipe(top_pipe_image)
    top.y = random_pipe_y
    pipes.append(top)

    bottom = Pipe(bottom_pipe_image)
    bottom.y = top.y + top.height + opening_space
    pipes.append(bottom)

# Timer for pipes
create_pipes_timer = pygame.USEREVENT + 0
pygame.time.set_timer(create_pipes_timer, 1500)

# -------------------------
# MAIN GAME LOOP
# -------------------------
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        # PIPE GENERATION
        if event.type == create_pipes_timer and game_state == "play" and not game_over:
            create_pipes()

        # ============================
        # KEYDOWN EVENTS ONLY
        # ============================
        if event.type == pygame.KEYDOWN:

            # -------- MENU CONTROLS --------
            if game_state == "menu":
                pygame.mixer.music.set_volume(0.15)
                if event.key == pygame.K_a:
                    selected_skin = (selected_skin - 1) % len(bird_skins)
                elif event.key == pygame.K_d:
                    selected_skin = (selected_skin + 1) % len(bird_skins)
                elif event.key == pygame.K_RETURN:
                    bird.img = bird_skins[selected_skin]
                    game_state = "play"
                

            # -------- PLAY CONTROLS --------
            elif game_state == "play":
              pygame.mixer.music.set_volume(0.25)
            if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_x):
                    velocity_y = -6
                    bird_flap_sounds[selected_skin].play()

            # -------- GAME OVER CONTROLS --------
            elif game_state == "game_over":
                pygame.mixer.music.set_volume(0.10)

                # Restart
                if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    bird.y = bird_y
                    velocity_y = 0
                    pipes.clear()
                    score = 0
                    game_over = False
                    played_game_over_sound = False
                    bird.img = bird_skins[selected_skin]
                    game_state = "play"

                # Return to Menu
                elif event.key == pygame.K_m:
                    bird.y = bird_y
                    velocity_y = 0
                    pipes.clear()
                    score = 0
                    game_over = False
                    played_game_over_sound = False
                    game_state = "menu"
    # -------------------------
    # GAME STATE LOGIC HANDLING
    # -------------------------

    if game_state == "menu":
        draw_menu()

    elif game_state == "play":
        if not game_over:
            move()
            draw()
        else:
            game_state = "game_over"

    elif game_state == "game_over":
        if not played_game_over_sound:
            go_sound.play()
            played_game_over_sound = True

        draw_game_over()

    pygame.display.update()
    clock.tick(60)
