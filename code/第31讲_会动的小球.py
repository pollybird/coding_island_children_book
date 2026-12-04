# 第30讲 pygame 实战（上）：会动的小球
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("会动的小球")

clock = pygame.time.Clock()

x = 100
y = 100
radius = 30
speed_x = 3
speed_y = 2

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. 更新状态：坐标往前走一小步
    x = x + speed_x
    y = y + speed_y

    # 2. 碰到左右墙：先贴住墙，再让横向速度反向
    if x < radius:
        x = radius
        speed_x = -speed_x
    elif x > 800 - radius:
        x = 800 - radius
        speed_x = -speed_x

    # 3. 碰到上下墙：先贴住墙，再让纵向速度反向
    if y < radius:
        y = radius
        speed_y = -speed_y
    elif y > 600 - radius:
        y = 600 - radius
        speed_y = -speed_y

    # 4. 画画面：清屏、画球、翻页
    screen.fill((135, 206, 235))
    pygame.draw.circle(screen, (255, 140, 60), (x, y), radius)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
