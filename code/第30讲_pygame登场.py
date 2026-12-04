# 第29讲 pygame 登场：打开游戏神殿的大门
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("代码岛的清晨")

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. 天空
    screen.fill((135, 206, 235))
    # 2. 草地
    pygame.draw.rect(screen, (100, 200, 120), (0, 450, 800, 150))
    # 3. 太阳
    pygame.draw.circle(screen, (255, 220, 0), (650, 100), 60)
    # 4. 白云：三个圆叠在一起
    pygame.draw.circle(screen, (255, 255, 255), (180, 120), 40)
    pygame.draw.circle(screen, (255, 255, 255), (220, 110), 50)
    pygame.draw.circle(screen, (255, 255, 255), (260, 120), 40)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
