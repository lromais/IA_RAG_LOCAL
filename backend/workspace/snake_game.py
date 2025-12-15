import random
import time
import pygame
from pygame.locals import *

# Define constants
define('SCREEN_WIDTH', 800)
define('SCREEN_HEIGHT', 600)
define('BLOCK_SIZE', 20)

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
title = 'Snake Game'
pygame.display.set_caption(title)
font = pygame.font.SysFont(None, 48)

class SnakeGame:
    def __init__(self):
        self.snake_positions = [(200, 200), (220, 200)]
        self.apple_position = (400, 300)
        self.direction = 'right'
        self.score = 0

    def draw_snake(self):
        for position in self.snake_positions:
            pygame.draw.rect(screen, (255, 255, 255), (position[0], position[1], BLOCK_SIZE, BLOCK_SIZE))

    def draw_apple(self):
        pygame.draw.rect(screen, (255, 0, 0), (self.apple_position[0], self.apple_position[1], BLOCK_SIZE, BLOCK_SIZE))

    def check_collision(self):
        if self.snake_positions[-1] == self.apple_position:
            self.score += 1
            self.apple_position = (random.randint(0, SCREEN_WIDTH - BLOCK_SIZE) // BLOCK_SIZE * BLOCK_SIZE, random.randint(0, SCREEN_HEIGHT - BLOCK_SIZE) // BLOCK_SIZE * BLOCK_SIZE)
        if any(position in self.snake_positions[:-1] for position in self.snake_positions):
            return 'game_over'

    def update_snake(self):
        new_head_position = self.snake_positions[-1]
        if self.direction == 'right':
            new_head_position = (new_head_position[0] + BLOCK_SIZE, new_head_position[1])
        elif self.direction == 'left':
            new_head_position = (new_head_position[0] - BLOCK_SIZE, new_head_position[1])
        elif self.direction == 'up':
            new_head_position = (new_head_position[0], new_head_position[1] - BLOCK_SIZE)
        elif self.direction == 'down':
            new_head_position = (new_head_position[0], new_head_position[1] + BLOCK_SIZE)

        self.snake_positions.append(new_head_position)

    def run(self):
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == QUIT:
                    return 'game_over'
                elif event.type == KEYDOWN:
                    if event.key == K_LEFT and self.direction != 'right':
                        self.direction = 'left'
                    elif event.key == K_RIGHT and self.direction != 'left':
                        self.direction = 'right'
                    elif event.key == K_UP and self.direction != 'down':
                        self.direction = 'up'
                    elif event.key == K_DOWN and self.direction != 'up':
                        self.direction = 'down'

            screen.fill((0, 0, 0))
            self.draw_snake()
            self.draw_apple()
            game_state = self.check_collision()
            if game_state == 'game_over':
                return game_state
            self.update_snake()

            pygame.display.flip()
            clock.tick(10)

    def start(self):
        return self.run()

if __name__ == '__main__':
    game = SnakeGame()
    result = game.start()
    if result == 'game_over':
        print('Game Over!')
