import pygame
import sys

pygame.init()

wideth = 800
height = 600
screen = pygame.display.set_mode((wideth, height))
pygame.display.set_caption("Moto Game")

background = pygame.image.load("images/park.jpeg")
dog = pygame.image.load("images/indian.webp")

background = pygame.transform.scale(background, (wideth, height))
dog = pygame.transform.scale(dog, (100, 100))

dog_x = 400
dog_y = 400
dog_step = 20

clock = pygame.time.Clock()

while True:
    screen.blit(background, (0, 0))
    screen.blit(dog, (dog_x, dog_y))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        dog_x -= dog_step
    if keys[pygame.K_RIGHT]:
        dog_x += dog_step


    screen.blit(background, (0, 0))
    screen.blit(dog, (dog_x, dog_y))
    pygame.display.update()
    clock.tick(30)




