import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 600, 600
GRID_SIZE = 20
GRID_W = WIDTH // GRID_SIZE
GRID_H = HEIGHT // GRID_SIZE
FPS = 10

# Colors
BLACK      = (0,   0,   0)
DARK_GREEN = (0,  150,  0)
GREEN      = (0,  200,  50)
RED        = (200, 30,  30)
WHITE      = (255, 255, 255)
GRAY       = (40,  40,  40)
YELLOW     = (255, 220,  0)

# Directions
UP    = (0, -1)
DOWN  = (0,  1)
LEFT  = (-1, 0)
RIGHT = (1,  0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🐍 Snake")
clock = pygame.time.Clock()
font_big  = pygame.font.SysFont("Arial", 48, bold=True)
font_med  = pygame.font.SysFont("Arial", 28)
font_small= pygame.font.SysFont("Arial", 20)


def draw_grid():
    for x in range(0, WIDTH, GRID_SIZE):
        pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y))


def draw_snake(snake):
    for i, (x, y) in enumerate(snake):
        color = GREEN if i == 0 else DARK_GREEN
        rect = pygame.Rect(x * GRID_SIZE + 1, y * GRID_SIZE + 1,
                           GRID_SIZE - 2, GRID_SIZE - 2)
        pygame.draw.rect(screen, color, rect, border_radius=4)
        if i == 0:
            # Eyes
            eye_size = 3
            if snake[0] != snake[-1]:  # not just head
                pygame.draw.circle(screen, WHITE,
                                   (x * GRID_SIZE + 5, y * GRID_SIZE + 5), eye_size)
                pygame.draw.circle(screen, WHITE,
                                   (x * GRID_SIZE + GRID_SIZE - 5, y * GRID_SIZE + 5), eye_size)


def draw_food(food):
    x, y = food
    rect = pygame.Rect(x * GRID_SIZE + 2, y * GRID_SIZE + 2,
                       GRID_SIZE - 4, GRID_SIZE - 4)
    pygame.draw.rect(screen, RED, rect, border_radius=6)
    # Shine
    pygame.draw.circle(screen, (255, 120, 120),
                       (x * GRID_SIZE + 6, y * GRID_SIZE + 6), 3)


def spawn_food(snake):
    while True:
        pos = (random.randint(0, GRID_W - 1), random.randint(0, GRID_H - 1))
        if pos not in snake:
            return pos


def show_message(title, subtitle=""):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 160))
    screen.blit(overlay, (0, 0))

    t = font_big.render(title, True, YELLOW)
    screen.blit(t, t.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40)))

    if subtitle:
        s = font_med.render(subtitle, True, WHITE)
        screen.blit(s, s.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20)))

    pygame.display.flip()


def game_loop():
    snake = [(GRID_W // 2, GRID_H // 2)]
    direction = RIGHT
    next_dir  = RIGHT
    food = spawn_food(snake)
    score = 0
    running = True

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_UP, pygame.K_w)    and direction != DOWN:
                    next_dir = UP
                elif event.key in (pygame.K_DOWN, pygame.K_s)  and direction != UP:
                    next_dir = DOWN
                elif event.key in (pygame.K_LEFT, pygame.K_a)  and direction != RIGHT:
                    next_dir = LEFT
                elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != LEFT:
                    next_dir = RIGHT

        direction = next_dir
        head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

        # Wall collision
        if not (0 <= head[0] < GRID_W and 0 <= head[1] < GRID_H):
            return score, "wall"

        # Self collision
        if head in snake:
            return score, "self"

        snake.insert(0, head)

        if head == food:
            score += 10
            food = spawn_food(snake)
        else:
            snake.pop()

        # Draw
        screen.fill(BLACK)
        draw_grid()
        draw_food(food)
        draw_snake(snake)

        # HUD
        hud = font_small.render(f"Score: {score}   |   Length: {len(snake)}", True, WHITE)
        screen.blit(hud, (8, 6))

        pygame.display.flip()

    return score, "quit"


def main():
    while True:
        # Start screen
        screen.fill(BLACK)
        draw_grid()
        show_message("🐍 SNAKE", "Press any key to start")
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.KEYDOWN:
                    waiting = False

        score, reason = game_loop()

        # Game over screen
        screen.fill(BLACK)
        draw_grid()
        msg = "You hit a wall!" if reason == "wall" else "You bit yourself!"
        show_message("GAME OVER", f"{msg}   Score: {score}   |   Press R to restart or Q to quit")
 


 show_message("GAME OVER", f"{msg}   Score: {score}   |   Press R to restart or Q to quit"
              waiting = true % restart 
              ResourceWarning # start 
              type = pygame.KEYDOWN % restart
              TITLE = "R to restart, Q to quit" % restart
              
              
              "event.type == pygame.KyeDOWN" % restart
              
              title = "R" % restart
              subtitle = "Q" % quit
              subtitile = "R to restart, Q to quit" % quit
              )
        waiting = True
        while waiting:
            title = 'R' % restart


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        waiting = False
                    elif event.key == pygame.K_q:
                        pygame.quit(); sys.exit()


if __name__ == "__main__":
    main()