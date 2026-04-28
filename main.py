import pygame
import random
import time
import os

WIDTH = 600
HEIGHT = 400
BLOCK_SIZE = 20
FPS = 10

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PINK = (255, 0, 128)
PURPLE = (255, 140, 255)
BABYPINK = (255, 171, 187)
RED = (255, 0, 0)

SCORE_FILE = "scores.txt"

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ussimäng")
clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 30)
big_font = pygame.font.SysFont(None, 50)

def random_food_position():
    x = random.randrange(0, WIDTH, BLOCK_SIZE)
    y = random.randrange(0, HEIGHT, BLOCK_SIZE)
    return (x, y)

def draw_snake(snake, color):
    for segment in snake:
        pygame.draw.rect(screen, color, (segment[0], segment[1], BLOCK_SIZE, BLOCK_SIZE))

def show_score(score):
    text = font.render(f"Skoor: {score}", True, BLACK)
    screen.blit(text, (10, 10))

def draw_button(text, x, y, w, h):
    pygame.draw.rect(screen, PINK, (x, y, w, h))
    label = font.render(text, True, BLACK)
    screen.blit(label, (x + w//2 - label.get_width()//2, y + h//2 - label.get_height()//2))
    return pygame.Rect(x, y, w, h)

def load_scores():
    if not os.path.exists(SCORE_FILE):
        return []
    with open(SCORE_FILE, "r") as f:
        scores = [int(line.strip()) for line in f.readlines()]
    return scores

def save_score(score):
    scores = load_scores()
    scores.append(score)
    scores = sorted(scores, reverse=True)[:5]
    with open(SCORE_FILE, "w") as f:
        for s in scores:
            f.write(str(s) + "\n")

def draw_leaderboard():
    scores = load_scores()
    y = 80
    title = font.render("EDETABEL", True, BLACK)
    screen.blit(title, (WIDTH - 150, 40))

    for i, s in enumerate(scores):
        text = font.render(f"{i+1}. {s}", True, BLACK)
        screen.blit(text, (WIDTH - 150, y))
        y += 25

def start_screen():
    while True:
        screen.fill(BABYPINK)

        title = big_font.render("Ussimäng", True, BLACK)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 80))

        draw_leaderboard()

        start_button = draw_button("START", WIDTH//2 - 75, 220, 150, 40)
        exit_button = draw_button("EXIT", WIDTH//2 - 75, 280, 150, 40)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_button.collidepoint(event.pos):
                    return
                if exit_button.collidepoint(event.pos):
                    pygame.quit()
                    quit()

def game_over_screen(score):

    save_score(score)

    while True:
        screen.fill(BABYPINK)

        text1 = big_font.render("Mäng läbi!", True, WHITE)
        text2 = font.render(f"Lõppskoor: {score}", True, BLACK)

        screen.blit(text1, (WIDTH//2 - text1.get_width()//2, 100))
        screen.blit(text2, (WIDTH//2 - text2.get_width()//2, 150))

        draw_leaderboard()

        restart_button = draw_button("RESTART", WIDTH//2 - 75, 250, 150, 40)
        exit_button = draw_button("EXIT", WIDTH//2 - 75, 310, 150, 40)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if restart_button.collidepoint(event.pos):
                    return True
                if exit_button.collidepoint(event.pos):
                    pygame.quit()
                    quit()

def game_loop():

    snake = [(100, 100)]   
    direction = (BLOCK_SIZE, 0)

    food = random_food_position()
    score = 0
    snake_color = PURPLE

    running = True

    while running:

        clock.tick(FPS)
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, BLOCK_SIZE):
                    direction = (0, -BLOCK_SIZE)
                elif event.key == pygame.K_DOWN and direction != (0, -BLOCK_SIZE):
                    direction = (0, BLOCK_SIZE)
                elif event.key == pygame.K_LEFT and direction != (BLOCK_SIZE, 0):
                    direction = (-BLOCK_SIZE, 0)
                elif event.key == pygame.K_RIGHT and direction != (-BLOCK_SIZE, 0):
                    direction = (BLOCK_SIZE, 0)

        head_x = snake[0][0] + direction[0]
        head_y = snake[0][1] + direction[1]
        new_head = (head_x, head_y)

        if (
            head_x < 0 or head_x >= WIDTH or
            head_y < 0 or head_y >= HEIGHT or
            new_head in snake
        ):
            return score

        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            food = random_food_position()

            snake_color = (
                random.randint(0,255),
                random.randint(0,255),
                random.randint(0,255)
            )

        else:
            snake.pop() 

        pygame.draw.rect(screen, RED, (food[0], food[1], BLOCK_SIZE, BLOCK_SIZE))

        draw_snake(snake, snake_color)
        show_score(score)

        pygame.display.update()

while True:

    start_screen()

    score = game_loop()

    restart = game_over_screen(score)

    if not restart:
        break

pygame.quit()