import pygame
import random

pygame.init()

# okno
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Matrix Text")

# kolory
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

font = pygame.font.SysFont("consolas", 24)

texts = ["HACKED", "GO", "STARTED", "404 ERROR", "ACCESS", "SYSTEM"]

drops = []
for i in range(20):
    x = random.randint(0, width)
    y = random.randint(-600, 0)
    speed = random.randint(2, 6)
    text = random.choice(texts)
    drops.append([x, y, speed, text])

clock = pygame.time.Clock()
running = True

while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for drop in drops:
        text_surface = font.render(drop[3], True, GREEN)
        screen.blit(text_surface, (drop[0], drop[1]))

        drop[1] += drop[2]

        if drop[1] > height:
            drop[1] = random.randint(-100, -20)
            drop[0] = random.randint(0, width)
            drop[3] = random.choice(texts)

    pygame.display.update()
    clock.tick(60)

pygame.quit()