import pygame
import random

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pygame hw")
BACKGROUND_COLOR = (240, 240, 240)
CHANGE_COLOR_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR_EVENT, 1500)

class CustomSprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height, start_x, start_y):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = start_x
        self.rect.y = start_y

    def change_color(self):
        random_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        self.image.fill(random_color)
sprite1 = CustomSprite((0, 102, 204), 60, 60, 250, 270)   # Starts Blue
sprite2 = CustomSprite((204, 0, 0), 60, 60, 450, 270)     # Starts Red

all_sprites = pygame.sprite.Group()
all_sprites.add(sprite1)
all_sprites.add(sprite2)

clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == CHANGE_COLOR_EVENT:
            sprite1.change_color()
            sprite2.change_color()
    screen.fill(BACKGROUND_COLOR)
    all_sprites.draw(screen)
    
    pygame.display.flip()
    clock.tick(60)
pygame.quit()