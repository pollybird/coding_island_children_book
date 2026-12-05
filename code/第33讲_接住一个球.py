# 第33讲 接住一个球：矩形碰撞与得分
import random

import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("接住一个球")

clock = pygame.time.Clock()
font = pygame.font.SysFont("simhei,microsoftyahei,pingfangsc,arialunicode", 36)

basket = pygame.Rect(340, 550, 120, 30)
basket_speed = 7

apple = pygame.Rect(380, -40, 40, 40)
apple_speed = 4

score = 0

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. 篮子左右移动
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        basket.x = basket.x - basket_speed
    if keys[pygame.K_RIGHT]:
        basket.x = basket.x + basket_speed

    if basket.x < 0:
        basket.x = 0
    if basket.x > 800 - basket.width:
        basket.x = 800 - basket.width

    # 2. 苹果往下掉
    apple.y = apple.y + apple_speed

    # 3. 两个矩形重叠，就算接住
    if basket.colliderect(apple):
        score = score + 1
        apple.x = random.randint(0, 760)
        apple.y = -40
    elif apple.y > 600:
        apple.x = random.randint(0, 760)
        apple.y = -40

    # 4. 画画面
    screen.fill((135, 206, 235))

    pygame.draw.rect(screen, (139, 90, 43), basket)
    pygame.draw.circle(screen, (220, 60, 60), apple.center, 20)

    score_text = font.render(f"得分：{score}", True, (30, 40, 60))
    screen.blit(score_text, (20, 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
