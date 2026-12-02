"""
Project 08 - Dunia Animasi Pixel
Materi   : Introduction to Pygame - jendela game, game loop, event, menggambar bentuk, animasi
Kontrol  : Tutup jendela untuk keluar
Jalankan : python 08_dunia_animasi_pixel.py   (butuh: pip install pygame)
"""
import pygame
pygame.init()
W, H = 800, 500
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Dunia Animasi Pixel")
clock = pygame.time.Clock()
x = 40
speed = 4
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    x += speed
    if x > W + 50:
        x = -50
    screen.fill((135, 206, 235))
    pygame.draw.circle(screen, (255, 220, 60), (680, 80), 45)
    for ax, ay in [(125, 100), (315, 75)]:
        pygame.draw.circle(screen, (255, 255, 255), (ax, ay), 26)
        pygame.draw.circle(screen, (255, 255, 255), (ax + 27, ay - 8), 33)
    pygame.draw.rect(screen, (70, 170, 80), (0, 400, W, 100))
    pygame.draw.rect(screen, (235, 170, 85), (320, 280, 140, 120))
    pygame.draw.polygon(screen, (175, 75, 70), [(300, 280), (390, 210), (480, 280)])
    pygame.draw.rect(screen, (80, 135, 220), (377, 340, 30, 60))
    pygame.draw.rect(screen, (45, 120, 245), (x, 350, 50, 50), border_radius=6)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
