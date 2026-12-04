# 第31讲 pygame 实战（下）：键盘控制小球
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("键盘控制小球")

clock = pygame.time.Clock()

player = pygame.image.load("小球.png").convert_alpha()
width = player.get_width()
height = player.get_height()

x = 360
y = 260
speed = 5

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. 看输入：这一帧哪些方向键被按住
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x = x - speed
    if keys[pygame.K_RIGHT]:
        x = x + speed
    if keys[pygame.K_UP]:
        y = y - speed
    if keys[pygame.K_DOWN]:
        y = y + speed

    # 2. 更新状态：别让小球跑出窗口
    if x < 0:
        x = 0
    if x > 800 - width:
        x = 800 - width
    if y < 0:
        y = 0
    if y > 600 - height:
        y = 600 - height

    # 3. 画画面
    screen.fill((135, 206, 235))
    screen.blit(player, (x, y))
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
