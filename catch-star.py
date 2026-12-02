
import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch The Star - Version 3")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 65)

WHITE = (255, 255, 255)
BACKGROUND = (15, 20, 45)
MOON = (210, 210, 230)

restart_button = pygame.Rect(200, 400, 200, 60)


def new_object():
    return {
        "x": random.randint(20, WIDTH - 20),
        "y": -20,
        "type": random.choices(
            ["star", "gold", "bomb"],
            weights=[65, 15, 20]
        )[0]
    }


def reset_game():
    return WIDTH // 2, 0, 3, new_object()


moon_x, score, lives, falling = reset_game()
running = True

while running:
    mouse_clicked = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mouse_clicked = True

    screen.fill(BACKGROUND)

    if lives > 0:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            moon_x -= 6
        if keys[pygame.K_RIGHT]:
            moon_x += 6

        moon_x = max(30, min(WIDTH - 30, moon_x))

        # Objects fall faster as the score increases
        speed = 5 + score // 10
        falling["y"] += speed

        if falling["type"] == "star":
            color = (255, 255, 0)
        elif falling["type"] == "gold":
            color = (255, 165, 0)
        else:
            color = (255, 50, 50)

        # Check if the moon catches an object
        if (
            abs(falling["x"] - moon_x) < 35
            and abs(falling["y"] - (HEIGHT - 50)) < 30
        ):
            if falling["type"] == "star":
                score += 1
            elif falling["type"] == "gold":
                score += 5
            else:
                lives -= 1

            falling = new_object()

        # Check if an object reaches the bottom
        if falling["y"] > HEIGHT:
            if falling["type"] != "bomb":
                lives -= 1
            falling = new_object()

        pygame.draw.circle(
            screen, MOON, (moon_x, HEIGHT - 50), 30
        )

        pygame.draw.circle(
            screen, color,
            (falling["x"], int(falling["y"])), 12
        )

        score_text = font.render(
            f"Score: {score}", True, WHITE
        )
        lives_text = font.render(
            f"Lives: {lives}", True, (255, 100, 100)
        )
        speed_text = font.render(
            f"Speed: {speed}", True, WHITE
        )

        screen.blit(score_text, (15, 15))
        screen.blit(lives_text, (450, 15))
        screen.blit(speed_text, (15, 55))

    else:
        game_over = big_font.render(
            "GAME OVER", True, WHITE
        )
        final_score = font.render(
            f"Final Score: {score}", True, WHITE
        )

        screen.blit(game_over, (150, 230))
        screen.blit(final_score, (210, 310))

        pygame.draw.rect(
            screen, (50, 150, 80),
            restart_button, border_radius=10
        )

        restart_text = font.render(
            "RESTART", True, WHITE
        )
        screen.blit(restart_text, (245, 417))

        if mouse_clicked and restart_button.collidepoint(
            pygame.mouse.get_pos()
        ):
            moon_x, score, lives, falling = reset_game()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
