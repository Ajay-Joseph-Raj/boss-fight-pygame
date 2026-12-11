import pygame

pygame.init()

clock = pygame.time.Clock()

font = pygame.font.Font(None, 30)

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Boss Fight")

player_x = 400
player_y = 300
player_hp = 20
game_over = False

boss_x = 350
boss_y = 50
boss_hp = 50

bullet_x = 400
bullet_y = 200
bullet_speed = 3

box_x = 200
box_y = 150
box_width = 400
box_height = 300

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player_x = player_x - 5

        if keys[pygame.K_RIGHT]:
            player_x = player_x + 5

        if keys[pygame.K_UP]:
            player_y = player_y - 5

        if keys[pygame.K_DOWN]:
            player_y = player_y + 5

        if player_x < 0:
            player_x = 0

        if player_x > 770:
            player_x = 770

        if player_y < 0:
            player_y = 0

        if player_y > 570:
            player_y = 570

        if player_x < box_x:
            player_x = box_x

        if player_x > box_x + box_width - 30:
            player_x = box_x + box_width - 30

        if player_y < box_y:
            player_y = box_y

        if player_y > box_y + box_height - 30:
            player_y = box_y + box_height - 30

        bullet_y = bullet_y + bullet_speed
        if bullet_y > 600:
            bullet_y = 200

        player_rect = pygame.Rect(player_x, player_y, 30, 30)
        bullet_rect = pygame.Rect(bullet_x - 8, bullet_y -8, 16, 16)

        if player_rect.colliderect(bullet_rect):
            player_hp = player_hp - 1
            bullet_y = 200

        if player_hp <= 0:
            game_over = True

    screen.fill((0, 0, 0)) 

    pygame.draw.rect(screen,(255,255,255),(box_x, box_y, box_width, box_height),1)
    pygame.draw.rect(screen,(255,0,0),(player_x, player_y, 30, 30))
    pygame.draw.rect(screen,(0,0,255), (boss_x,boss_y, 100, 50))
    pygame.draw.circle(screen,(150,0,150), (bullet_x, bullet_y), 8)

    hp_text = font.render("HP: " + str(player_hp),True,(255,255,255))
    screen.blit(hp_text, (20, 20))

    if game_over:
        game_over_text = font.render("GAME OVER",True,(255,0,0))
        screen.blit(game_over_text, (330, 280))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()