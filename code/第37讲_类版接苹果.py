# 第37讲 用类重写接苹果：对象、方法与综合重构
import random

import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("接苹果·类版")

clock = pygame.time.Clock()
font = pygame.font.SysFont("simhei,microsoftyahei,pingfangsc,arialunicode", 36)
big_font = pygame.font.SysFont("simhei,microsoftyahei,pingfangsc,arialunicode", 64)


class Apple:
    def __init__(self, x, y, speed, value=1):
        self.x = x
        self.y = y
        self.speed = speed
        self.value = value

    def rect(self):
        return pygame.Rect(self.x, self.y, 40, 40)

    def move(self):
        self.y = self.y + self.speed

    def reset(self, base_speed):
        self.x = random.randint(0, 760)
        self.y = random.randint(-300, -40)
        self.speed = base_speed

    def draw(self, screen):
        pygame.draw.circle(screen, (220, 60, 60), (self.x + 20, self.y + 20), 20)


class GoldenApple(Apple):
    def __init__(self, x, y, speed):
        super().__init__(x, y, speed)
        self.value = 3

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 200, 0), (self.x + 20, self.y + 20), 20)


class Basket:
    def __init__(self):
        self.rect = pygame.Rect(340, 550, 120, 30)
        self.speed = 7

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x = self.rect.x - self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x = self.rect.x + self.speed

        if self.rect.x < 0:
            self.rect.x = 0
        if self.rect.x > 800 - self.rect.width:
            self.rect.x = 800 - self.rect.width

    def draw(self, screen):
        pygame.draw.rect(screen, (139, 90, 43), self.rect)


basket = Basket()

state = {"score": 0, "lives": 3}
base_speed = 3
next_speed_score = 5
game_over = False


def create_apples(count):
    apples = []
    for i in range(count):
        x = random.randint(0, 760)
        y = random.randint(-300, -40)
        if i == 0:
            apples.append(GoldenApple(x, y, base_speed))
        else:
            apples.append(Apple(x, y, base_speed))
    return apples


apples = create_apples(3)


def reset_game():
    global apples, base_speed, next_speed_score, game_over

    state["score"] = 0
    state["lives"] = 3
    base_speed = 3
    next_speed_score = 5
    game_over = False
    basket.rect.x = 340
    apples = create_apples(3)


running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if game_over and event.key == pygame.K_r:
                reset_game()

    if not game_over:
        keys = pygame.key.get_pressed()
        basket.move(keys)

        for apple in apples:
            if game_over:
                break

            apple.move()

            if basket.rect.colliderect(apple.rect()):
                state["score"] = state["score"] + apple.value
                if state["score"] >= next_speed_score:
                    base_speed = base_speed + 1
                    next_speed_score = next_speed_score + 5
                apple.reset(base_speed)
            elif apple.y > 600:
                state["lives"] = state["lives"] - 1
                if state["lives"] < 0:
                    state["lives"] = 0
                if state["lives"] == 0:
                    game_over = True
                apple.reset(base_speed)

    screen.fill((135, 206, 235))
    basket.draw(screen)
    for apple in apples:
        apple.draw(screen)

    score_text = font.render(f"得分：{state['score']}", True, (30, 40, 60))
    lives_text = font.render(f"生命：{state['lives']}", True, (30, 40, 60))
    screen.blit(score_text, (20, 20))
    screen.blit(lives_text, (20, 60))

    if game_over:
        over_text = big_font.render("游戏结束", True, (200, 40, 40))
        hint_text = font.render("按 R 重新开始", True, (30, 40, 60))
        screen.blit(over_text, (400 - over_text.get_width() // 2, 240))
        screen.blit(hint_text, (400 - hint_text.get_width() // 2, 330))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
