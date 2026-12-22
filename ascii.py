
import pygame
import cv2
import numpy as np
import random
import math

# ==========================================
#                 SETTINGS
# ==========================================

VIDEO = "girl_video.mp4"

COLS = 150
FONT_SIZE = 10

PLAYBACK_SPEED = 0.5

BRIGHTNESS = 30
CONTRAST = 1.35
SATURATION = 1.4

ASCII_CHARS = " .'`^,:;Il!i><~+_-?][}{1)(|\\/*tfjrxnuvczXYUJCLQ0OZmwqpdbkhao#MW&8%B@$"

ANIMATION_DURATION = 4.0

# ==========================================
#              INITIALIZATION
# ==========================================

pygame.init()

font = pygame.font.SysFont(
    "consolas",
    FONT_SIZE,
    bold=True
)

CELL_W, CELL_H = font.size("M")

cap = cv2.VideoCapture(VIDEO)

if not cap.isOpened():
    raise SystemExit("Cannot open video!")

fps = cap.get(cv2.CAP_PROP_FPS)

if fps <= 0:
    fps = 30

video_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
video_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

ROWS = max(
    1,
    int(COLS * video_h / video_w * CELL_W / CELL_H)
)

WIDTH = COLS * CELL_W
HEIGHT = ROWS * CELL_H

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption(
    "Romantic ASCII Eyes - Particle Reveal"
)

clock = pygame.time.Clock()

char_cache = {}

# ==========================================
#          CHARACTER RENDERING
# ==========================================

def get_character(char, color):

    key = (char, color)

    if key not in char_cache:

        char_cache[key] = font.render(
            char,
            True,
            color
        )

    return char_cache[key]


# ==========================================
#            FRAME PROCESSING
# ==========================================

def process_frame(frame):

    frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    small = cv2.resize(
        frame,
        (COLS, ROWS),
        interpolation=cv2.INTER_AREA
    )

    small = cv2.convertScaleAbs(
        small,
        alpha=CONTRAST,
        beta=BRIGHTNESS
    )

    hsv = cv2.cvtColor(
        small,
        cv2.COLOR_RGB2HSV
    )

    hsv[:, :, 1] = np.clip(
        hsv[:, :, 1].astype(np.float32) * SATURATION,
        0,
        255
    ).astype(np.uint8)

    small = cv2.cvtColor(
        hsv,
        cv2.COLOR_HSV2RGB
    )

    gray = cv2.cvtColor(
        small,
        cv2.COLOR_RGB2GRAY
    )

    return small, gray


# ==========================================
#           CREATE ASCII FRAME
# ==========================================

def create_ascii_frame(frame):

    small, gray = process_frame(frame)

    characters = []

    for y in range(ROWS):

        for x in range(COLS):

            brightness = int(gray[y, x])

            index = int(
                brightness / 255 *
                (len(ASCII_CHARS) - 1)
            )

            char = ASCII_CHARS[index]

            r, g, b = small[y, x]

            color = (
                min(255, int(r * 1.2 + 15)),
                min(255, int(g * 1.2 + 15)),
                min(255, int(b * 1.2 + 15))
            )

            characters.append(
                (char, color)
            )

    return characters


# ==========================================
#          PARTICLE ANIMATION
# ==========================================

def create_particles():

    particles = []

    for y in range(ROWS):

        for x in range(COLS):

            target_x = x * CELL_W
            target_y = y * CELL_H

            # Random starting positions
            angle = random.uniform(0, 2 * math.pi)

            distance = random.uniform(
                max(WIDTH, HEIGHT) * 0.4,
                max(WIDTH, HEIGHT) * 1.2
            )

            start_x = (
                target_x + math.cos(angle) * distance
            )

            start_y = (
                target_y + math.sin(angle) * distance
            )

            particles.append({
                "start": (start_x, start_y),
                "target": (target_x, target_y)
            })

    return particles


# ==========================================
#          SMOOTH INTERPOLATION
# ==========================================

def ease_out(t):

    return 1 - (1 - t) ** 3


# ==========================================
#             MAIN ANIMATION
# ==========================================

running = True

first_frame = True
animation_started = False
animation_complete = False

particles = []
ascii_frame = []

animation_clock = pygame.time.Clock()

while running:

    dt = clock.tick(60) / 1000.0

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            # Replay particle animation
            if event.key == pygame.K_SPACE:
                animation_started = False
                animation_complete = False
                first_frame = True

    # ======================================
    #       READ VIDEO FRAME
    # ======================================

    if first_frame:

        ret, frame = cap.read()

        if not ret:
            break

        ascii_frame = create_ascii_frame(frame)

        particles = create_particles()

        animation_started = True
        animation_time = 0

        first_frame = False

    # ======================================
    #       PARTICLE RECONSTRUCTION
    # ======================================

    if not animation_complete:

        animation_time += dt

        progress = min(
            animation_time / ANIMATION_DURATION,
            1.0
        )

        smooth_progress = ease_out(progress)

        screen.fill((3, 3, 10))

        for i, particle in enumerate(particles):

            char, color = ascii_frame[i]

            if char == " ":
                continue

            sx, sy = particle["start"]
            tx, ty = particle["target"]

            # Character moves from scattered position
            # to its original image position

            px = sx + (tx - sx) * smooth_progress
            py = sy + (ty - sy) * smooth_progress

            surface = get_character(
                char,
                color
            )

            screen.blit(
                surface,
                (int(px), int(py))
            )

        pygame.display.flip()

        if progress >= 1.0:
            animation_complete = True

        continue

    # ======================================
    #          PLAYING THE VIDEO
    # ======================================

    ret, frame = cap.read()

    if not ret:

        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    ascii_frame = create_ascii_frame(frame)

    screen.fill((3, 3, 10))

    for i, (char, color) in enumerate(ascii_frame):

        if char == " ":
            continue

        x = i % COLS
        y = i // COLS

        surface = get_character(
            char,
            color
        )

        screen.blit(
            surface,
            (x * CELL_W, y * CELL_H)
        )

    pygame.display.flip()

    # Half-speed video
    clock.tick(fps * PLAYBACK_SPEED)


# ==========================================
#                CLEANUP
# ==========================================

cap.release()
pygame.quit()
