
import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch The Star - Version 1")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

moon_x = WIDTH // 2
moon_y = HEIGHT - 50
star_x = random.randint(20, WIDTH - 20)
star_y = 0
score = 0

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
    star_y += 5

    if abs(star_x - moon_x) < 35 and abs(star_y - moon_y) < 30:
        score += 1
        star_x = random.randint(20, WIDTH - 20)
        star_y = 0

    if star_y > HEIGHT:
        star_x = random.randint(20, WIDTH - 20)
        star_y = 0

    screen.fill((15, 20, 45))

    pygame.draw.circle(screen, (210, 210, 230),
                       (moon_x, moon_y), 30)

    pygame.draw.circle(screen, (255, 220, 0),
                       (star_x, star_y), 12)

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (15, 15))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
