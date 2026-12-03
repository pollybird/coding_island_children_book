# 第34讲 类与对象：造一个会自己动的苹果
import random

import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("会自己动的苹果")

clock = pygame.time.Clock()
font = pygame.font.SysFont("simhei,microsoftyahei,pingfangsc,arialunicode", 36)


class Apple:
    def __init__(self, x, y, speed):
        self.x = x
        self.y = y
        self.speed = speed

    def move(self):
        self.y = self.y + self.speed

    def reset(self):
        self.x = random.randint(0, 760)
        self.y = random.randint(-300, -40)

    def draw(self, screen):
        pygame.draw.circle(screen, (220, 60, 60), (self.x + 20, self.y + 20), 20)


apples = [
    Apple(100, -40, 3),
    Apple(400, -200, 4),
    Apple(650, -100, 5)
]

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for apple in apples:
        apple.move()
        if apple.y > 600:
            apple.reset()

    screen.fill((135, 206, 235))

    for apple in apples:
        apple.draw(screen)

    title = font.render(f"一共 {len(apples)} 个苹果", True, (30, 40, 60))
    screen.blit(title, (20, 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
