import pygame
import random
import math

pygame.init()

clock = pygame.time.Clock()

font = pygame.font.Font(None, 30)

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Boss Fight")

player_x = 400
player_y = 300
player_hp = 20
game_over = False
victory = False


boss_x = 350
boss_y = 50
boss_hp = 50

fire_timer = 0
fire_delay = 60
player_fire_timer = 0
player_fire_delay = 20

bullets = [
    [400, 200, 3],
    [300, 250, 5],
    [500, 300, 2]
]

aimed_bullets = []

player_bullets = []

bullets_to_remove = []

box_x = 200
box_y = 150
box_width = 400
box_height = 300

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if game_over and event.key == pygame.K_r:
                player_hp = 20
                boss_hp = 50
                game_over = False
                victory = False

                bullets = [
                    [400, 200, 3],
                    [300, 250, 5],
                    [500, 300, 2]
                ]

                aimed_bullets.clear()
                player_bullets.clear()
                bullets_to_remove.clear()

                fire_timer = 0
                player_fire_timer = 0

                player_x = 400
                player_y = 300
                
    if not game_over:

        keys = pygame.key.get_pressed()

        player_fire_timer += 1
        if keys[pygame.K_SPACE] and player_fire_timer >= player_fire_delay:
            player_fire_timer = 0
            player_bullets.append([player_x + 15, player_y])

        fire_timer += 1

        if fire_timer >= fire_delay:
            fire_timer = 0

            dx = (player_x + 15) - (boss_x + 50)
            dy = (player_y + 15) - (boss_y + 25)

            distance = math.sqrt(dx ** 2 + dy ** 2)

            speed_x = (dx / distance) * 4
            speed_y = (dy / distance) * 4

            aimed_bullets.append([boss_x + 50, boss_y + 25, speed_x, speed_y])
            

        if keys[pygame.K_LEFT]:
            player_x = player_x - 5

        if keys[pygame.K_RIGHT]:
            player_x = player_x + 5

        if keys[pygame.K_UP]:
            player_y = player_y - 5

        if keys[pygame.K_DOWN]:
            player_y = player_y + 5
            
        if player_x < box_x:
            player_x = box_x

        if player_x > box_x + box_width - 30:
            player_x = box_x + box_width - 30

        if player_y < box_y:
            player_y = box_y

        if player_y > box_y + box_height - 30:
            player_y = box_y + box_height - 30

        #player bullets 

        for bullet in player_bullets:
            bullet[1] -= 7

        boss_rect = pygame.Rect(boss_x, boss_y, 100, 50)

        for bullet in player_bullets:
            bullet_rect = pygame.Rect(
                bullet[0] - 5,
                bullet[1] - 5,
                10,
                10
            )

            if boss_rect.colliderect(bullet_rect):
                boss_hp -= 1
                bullets_to_remove.append(bullet)
            elif bullet[1] < 0:
                bullets_to_remove.append(bullet)

        for bullet in bullets_to_remove:
            player_bullets.remove(bullet)

        bullets_to_remove.clear()

        for bullet in bullets:
            bullet[1] = bullet[1] + bullet[2]

            if bullet[1] > 600:
                bullets_to_remove.append(bullet)

        for bullet in bullets_to_remove:
                    bullets.remove(bullet)

        bullets_to_remove.clear()

        player_rect = pygame.Rect(player_x, player_y, 30, 30)

        for bullet in bullets:
            bullet_rect = pygame.Rect(
                bullet[0] - 8, bullet[1] - 8,
                16, 16
            )
            if player_rect.colliderect(bullet_rect):
                player_hp = player_hp - 1
                bullets_to_remove.append(bullet)

        for bullet in bullets_to_remove:
            bullets.remove(bullet)

        bullets_to_remove.clear()

        if len(bullets) < 3:
            bullets.append([random.randint(220, 580), 150, random.randint(2, 6)])

        for bullet in aimed_bullets:
            bullet[0] += bullet[2]
            bullet[1] += bullet[3]

            bullet_rect = pygame.Rect(
                int(bullet[0]) - 8,
                int(bullet[1]) - 8,
                16, 16
            )

            hit_player = player_rect.colliderect(bullet_rect)

            out_of_bounds = (bullet[0] < 0 or bullet[0] > 800 or bullet[1] < 0 or bullet[1] > 600)

            if hit_player:
                player_hp -= 1

            if hit_player or out_of_bounds:
                bullets_to_remove.append(bullet)
                
        for bullet in bullets_to_remove:
                aimed_bullets.remove(bullet)
                
        bullets_to_remove.clear()

        if player_hp <= 0:
            game_over = True

        if boss_hp <= 0:
            victory = True
            game_over = True

    # Drawings

    screen.fill((0, 0, 0)) 

    pygame.draw.rect(screen,(255,255,255),(box_x, box_y, box_width, box_height),1)
    pygame.draw.rect(screen,(255,0,0),(player_x, player_y, 30, 30))
    pygame.draw.rect(screen,(0,0,255), (boss_x,boss_y, 100, 50))

    for bullet in player_bullets:
        pygame.draw.circle(
            screen, (0, 255, 255),
            (int(bullet[0]), int(bullet[1])),
            5
        )

    for bullet in bullets:
        pygame.draw.circle(
            screen,(150, 0, 150),
            (bullet[0], bullet[1]),
            8
        )

    for bullet in aimed_bullets:
        pygame.draw.circle(
            screen,(255, 200, 0),
            (int(bullet[0]), int(bullet[1])),
            8
        )
    hp_text = font.render("HP: " + str(player_hp),True,(255,255,255))
    screen.blit(hp_text, (20, 20))

    boss_text = font.render("BOSS HP: " + str(boss_hp), True, (255,255,255))
    screen.blit(boss_text, (600, 20))

    if game_over:
        if victory:
            end_text = font.render("YOU WIN!", True, (0, 255, 0))
        else:
            end_text = font.render("GAME OVER", True, (255, 0, 0))

        screen.blit(end_text, (330, 280))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()