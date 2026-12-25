import pygame
import sys
import math
import random

pygame.init()
screen = pygame.display.set_mode((1280, 720))

circle_pos = (640, 360)

font = pygame.font.Font(None, 36)

score = 0 
game_duration = 30_000
start_time = pygame.time.get_ticks()

def check_circle_collision() -> bool:
    mouse_pos = pygame.mouse.get_pos()
    if math.sqrt((mouse_pos[0] - circle_pos[0])**2 + (mouse_pos[1] - circle_pos[1])**2) <= 50:
        return True
    return False

while True:
    elapsed_time = pygame.time.get_ticks() - start_time
    time_left = max(0, (game_duration - elapsed_time + 999) // 1000)
    game_over = elapsed_time >= game_duration

    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if not game_over and event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1: #left mouse button
                if check_circle_collision():
                    circle_pos = (random.randint(0, 1280), random.randint(0, 720))
                    score += 1
    score_text = font.render(f'Score: {score}', True, 'black')
    timer_text = font.render(f'Time: {time_left}', True, 'black')


    screen.fill('lightblue')

    if not game_over:
        pygame.draw.circle(screen, 'red', circle_pos, 50)
    screen.blit(score_text, (50, 50))
    screen.blit(timer_text, (50, 90))
    if game_over:
        game_over_text = font.render('GAME OVER', True, 'black')
        screen.blit(game_over_text, (50, 130))

    pygame.display.update()