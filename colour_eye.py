import cv2
import pygame
import sys
import random

VIDEO_PATH = "eye.mp4"

COLS = 110
ASCII_CHARS = " .:-=+*#%@"

pygame.init()

font = pygame.font.SysFont("Courier New", 9, bold=True)

CELL_W = font.size("A")[0]
CELL_H = font.get_linesize()

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    print("Cannot open video!")
    sys.exit()

fps = cap.get(cv2.CAP_PROP_FPS)
if fps <= 0:
    fps = 30

ret, frame = cap.read()

if not ret:
    print("No video frames!")
    sys.exit()

h, w = frame.shape[:2]

ROWS = int(COLS * h / w * CELL_W / CELL_H)

screen = pygame.display.set_mode(
    (COLS * CELL_W, ROWS * CELL_H)
)

pygame.display.set_caption("Colorful ASCII Video")

clock = pygame.time.Clock()

max_index = len(ASCII_CHARS) - 1

running = True

# Intro animation: pixels come in one by one, assembling the first frame
intro_small = cv2.resize(frame, (COLS, ROWS), interpolation=cv2.INTER_AREA)
intro_rgb = cv2.cvtColor(intro_small, cv2.COLOR_BGR2RGB)
intro_gray = cv2.cvtColor(intro_small, cv2.COLOR_BGR2GRAY)

cells = []
for y in range(ROWS):
    for x in range(COLS):
        brightness = intro_gray[y, x]
        index = int(brightness / 255 * max_index)
        char = ASCII_CHARS[index]
        if char != " ":
            r, g, b = intro_rgb[y, x]
            cells.append((x, y, char, int(r), int(g), int(b)))

random.shuffle(cells)

revealed = []
batch = max(1, len(cells) // 120)  # assemble over ~2 seconds

for i in range(0, len(cells), batch):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
    if not running:
        break

    revealed.extend(cells[i:i + batch])
    screen.fill((0, 0, 0))
    for (x, y, char, r, g, b) in revealed:
        text = font.render(char, True, (r, g, b))
        screen.blit(text, (x * CELL_W, y * CELL_H))

    pygame.display.flip()
    clock.tick(60)

# brief pause on the fully assembled frame
if running:
    pygame.time.delay(300)

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    if not ret:
        break

    # Resize frame
    small = cv2.resize(
        frame, (COLS, ROWS),
        interpolation=cv2.INTER_AREA
    )

    # Convert to RGB
    rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

    # Grayscale for character selection
    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)

    screen.fill((0, 0, 0))

    for y in range(ROWS):
        for x in range(COLS):

            brightness = gray[y, x]

            index = int(brightness / 255 * max_index)

            char = ASCII_CHARS[index]

            if char != " ":

                # Original pixel colour
                r, g, b = rgb[y, x]

                text = font.render(
                    char, True, (int(r), int(g), int(b))
                )

                screen.blit(
                    text,
                    (x * CELL_W, y * CELL_H)
                )

    pygame.display.flip()

    clock.tick(fps)

    ret, frame = cap.read()

cap.release()
pygame.quit()
