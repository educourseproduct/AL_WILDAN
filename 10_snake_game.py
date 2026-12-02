"""
Project 10 - Snake Game (Ular Lapar)
Materi   : Pygame - list sebagai badan ular, grid, event keyboard,
           collision, skor, level kecepatan, game over & restart
Kontrol  : Panah / WASD untuk bergerak, P untuk pause, R untuk main lagi
Jalankan : python 10_snake_game.py   (butuh: pip install pygame)
"""
import pygame
import random

pygame.init()
CELL = 25
COLS, ROWS = 28, 20
W, H = COLS * CELL, ROWS * CELL + 60      # 60 px atas untuk papan skor
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Snake Game - Ular Lapar")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 34)
big = pygame.font.Font(None, 72)

ARAH = {
    pygame.K_UP: (0, -1), pygame.K_w: (0, -1),
    pygame.K_DOWN: (0, 1), pygame.K_s: (0, 1),
    pygame.K_LEFT: (-1, 0), pygame.K_a: (-1, 0),
    pygame.K_RIGHT: (1, 0), pygame.K_d: (1, 0),
}
high_score = 0


def posisi_makanan():
    """Pilih sel kosong secara acak (tidak menimpa badan ular)."""
    kosong = [(x, y) for x in range(COLS) for y in range(ROWS) if (x, y) not in snake]
    return random.choice(kosong)


def reset():
    global snake, arah, arah_baru, food, score, state
    snake = [(6, 10), (5, 10), (4, 10)]   # kepala = elemen pertama list
    arah = arah_baru = (1, 0)
    food = posisi_makanan()
    score = 0
    state = "PLAYING"


def kecepatan():
    """Semakin tinggi skor, semakin cepat ular (maksimal 15 langkah/detik)."""
    return min(15, 7 + score // 50)


def gambar_sel(x, y, warna, radius=6):
    pygame.draw.rect(screen, warna, (x * CELL + 1, y * CELL + 61, CELL - 2, CELL - 2),
                     border_radius=radius)


reset()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key in ARAH and state == "PLAYING":
                dx, dy = ARAH[event.key]
                if (dx, dy) != (-arah[0], -arah[1]):   # tidak boleh berbalik arah
                    arah_baru = (dx, dy)
            elif event.key == pygame.K_p and state in ("PLAYING", "PAUSE"):
                state = "PAUSE" if state == "PLAYING" else "PLAYING"
            elif event.key == pygame.K_r and state == "OVER":
                reset()

    if state == "PLAYING":
        arah = arah_baru
        kepala = (snake[0][0] + arah[0], snake[0][1] + arah[1])
        keluar = not (0 <= kepala[0] < COLS and 0 <= kepala[1] < ROWS)
        if keluar or kepala in snake[:-1]:
            state = "OVER"
            high_score = max(high_score, score)
        else:
            snake.insert(0, kepala)
            if kepala == food:
                score += 10
                if len(snake) < COLS * ROWS:
                    food = posisi_makanan()
            else:
                snake.pop()          # ular hanya memanjang saat makan

    # ---------- Gambar ----------
    screen.fill((30, 40, 55))
    pygame.draw.rect(screen, (20, 28, 40), (0, 0, W, 60))
    for x in range(COLS):
        for y in range(ROWS):
            if (x + y) % 2 == 0:
                pygame.draw.rect(screen, (36, 48, 65), (x * CELL, y * CELL + 60, CELL, CELL))
    gambar_sel(*food, (240, 80, 70), radius=12)
    for i, (x, y) in enumerate(snake):
        gambar_sel(x, y, (120, 230, 110) if i == 0 else (60, 180, 90))
    info = f"Skor: {score}   High Score: {high_score}   Level: {kecepatan() - 6}"
    screen.blit(font.render(info, True, (255, 255, 255)), (16, 18))

    if state == "PAUSE":
        teks = big.render("PAUSE", True, (255, 220, 60))
        screen.blit(teks, teks.get_rect(center=(W // 2, H // 2)))
    elif state == "OVER":
        teks = big.render("GAME OVER", True, (255, 180, 80))
        sub = font.render("Tekan R untuk main lagi", True, (255, 255, 255))
        screen.blit(teks, teks.get_rect(center=(W // 2, H // 2 - 20)))
        screen.blit(sub, sub.get_rect(center=(W // 2, H // 2 + 35)))

    pygame.display.flip()
    clock.tick(kecepatan())

pygame.quit()
