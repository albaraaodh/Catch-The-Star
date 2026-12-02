
import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch The Star - Version 2")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

moon_x = WIDTH // 2
moon_y = HEIGHT - 50
score = 0
lives = 3

def new_object():
    return {
        "x": random.randint(20, WIDTH - 20),
        "y": -20,
        "type": random.choices(
            ["star", "gold", "bomb"],
            weights=[65, 15, 20]
        )[0]
    }

falling = new_object()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        moon_x -= 6
    if keys[pygame.K_RIGHT]:
        moon_x += 6

    moon_x = max(30, min(WIDTH - 30, moon_x))
    falling["y"] += 5

    if falling["type"] == "star":
        color = (255, 255, 0)
    elif falling["type"] == "gold":
        color = (255, 165, 0)
    else:
        color = (255, 50, 50)

    if (
        abs(falling["x"] - moon_x) < 35
        and abs(falling["y"] - moon_y) < 30
    ):
        if falling["type"] == "star":
            score += 1
        elif falling["type"] == "gold":
            score += 5
        else:
            lives -= 1

        falling = new_object()

    if falling["y"] > HEIGHT:
        if falling["type"] != "bomb":
            lives -= 1
        falling = new_object()

    screen.fill((15, 20, 45))

    pygame.draw.circle(
        screen, (210, 210, 230), (moon_x, moon_y), 30
    )

    pygame.draw.circle(
        screen, color, (falling["x"], falling["y"]), 12
    )

    score_text = font.render(
        f"Score: {score}", True, (255, 255, 255)
    )
    lives_text = font.render(
        f"Lives: {lives}", True, (255, 100, 100)
    )

    screen.blit(score_text, (15, 15))
    screen.blit(lives_text, (450, 15))

    if lives <= 0:
        running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
