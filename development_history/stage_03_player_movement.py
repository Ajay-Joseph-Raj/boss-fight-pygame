import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Boss Fight")

player_x = 400
player_y = 300

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_x = player_x - 5

    if keys[pygame.K_RIGHT]:
        player_x = player_x + 5

    if keys[pygame.K_UP]:
        player_y = player_y - 5

    if keys[pygame.K_DOWN]:
        player_y = player_y + 5

    screen.fill((0, 0, 0))

    pygame.draw.rect(screen,(255,255,255),(player_x, player_y, 30, 30))
    pygame.display.flip()

pygame.quit()