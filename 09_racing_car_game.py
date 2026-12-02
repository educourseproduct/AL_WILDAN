"""
Project 09 - Racing Car Game (Balapan Kota Neon)
Materi   : Pygame - kontrol keyboard, Rect & collision, random, skor, turbo, game over & restart
Kontrol  : Panah untuk bergerak, SPACE untuk turbo, R untuk main lagi
Jalankan : python 09_racing_car_game.py   (butuh: pip install pygame)
"""
import pygame
import random
pygame.init()
W, H = 800, 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Balapan Kota Neon")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
road = pygame.Rect(200, 0, 400, H)
car = pygame.Rect(375, 460, 50, 85)
enemy = pygame.Rect(random.randint(210, 540), -110, 50, 85)
score = 0
over = False
mark = 0
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and over:
            over = False
            score = 0
            car.topleft = (375, 460)
            enemy.topleft = (random.randint(210, 540), -110)
    keys = pygame.key.get_pressed()
    turbo = keys[pygame.K_SPACE]
    if not over:
        speed = 12 if turbo else 8
        if keys[pygame.K_LEFT]: car.x -= speed
        if keys[pygame.K_RIGHT]: car.x += speed
        if keys[pygame.K_UP]: car.y -= speed
        if keys[pygame.K_DOWN]: car.y += speed
        car.clamp_ip(road)
        enemy.y += 6
        mark = (mark + 6) % 80
        if enemy.top > H:
            score += 10
            enemy.topleft = (random.randint(210, 540), -110)
        if car.colliderect(enemy): over = True
    screen.fill((45, 160, 85))
    pygame.draw.rect(screen, (60, 60, 65), road)
    pygame.draw.line(screen, (245, 215, 65), (200, 0), (200, H), 5)
    pygame.draw.line(screen, (245, 215, 65), (600, 0), (600, H), 5)
    for y in range(-80, H, 80):
        pygame.draw.rect(screen, (255, 255, 255), (395, y + mark, 10, 40))
    for obj, color in [(car, (45, 145, 250)), (enemy, (240, 80, 70))]:
        pygame.draw.rect(screen, color, obj, border_radius=9)
        pygame.draw.rect(screen, (25, 35, 50), (obj.x+10, obj.y+15, 30, 18), border_radius=4)
        pygame.draw.rect(screen, (25, 35, 50), (obj.x+10, obj.y+56, 30, 15), border_radius=4)
    screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (16, 20))
    if turbo and not over:
        screen.blit(font.render("TURBO", True, (255, 220, 60)), (16, 60))
    if over:
        screen.blit(font.render("GAME OVER - Tekan R", True, (255, 255, 255)), (225, 270))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
