# 第33讲 完整接苹果：多球、生命值与难度
import random

import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("接苹果")

clock = pygame.time.Clock()
font = pygame.font.SysFont("simhei,microsoftyahei,pingfangsc,arialunicode", 36)
big_font = pygame.font.SysFont("simhei,microsoftyahei,pingfangsc,arialunicode", 64)

basket = pygame.Rect(340, 550, 120, 30)
basket_speed = 7

state = {"score": 0, "lives": 3}
base_speed = 3
game_over = False
apples = []


def create_apples():
    """重新生成 3 个苹果，放到窗口上方。"""
    global apples

    apples = []
    for _ in range(3):
        apples.append({
            "x": random.randint(0, 760),
            "y": random.randint(-300, -40),
            "speed": base_speed
        })


def reset_game():
    """把分数、生命、苹果和篮子全部恢复。"""
    global base_speed, game_over

    state["score"] = 0
    state["lives"] = 3
    base_speed = 3
    game_over = False
    basket.x = 340
    create_apples()


create_apples()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if game_over and event.key == pygame.K_r:
                reset_game()

    if not game_over:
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

        # 2. 每个苹果都往下掉
        for apple in apples:
            if game_over:
                break

            apple["y"] = apple["y"] + apple["speed"]
            apple_rect = pygame.Rect(apple["x"], apple["y"], 40, 40)

            if basket.colliderect(apple_rect):
                state["score"] = state["score"] + 1
                if state["score"] % 5 == 0:
                    base_speed = base_speed + 1
                apple["x"] = random.randint(0, 760)
                apple["y"] = random.randint(-300, -40)
                apple["speed"] = base_speed
            elif apple["y"] > 600:
                state["lives"] = state["lives"] - 1
                if state["lives"] < 0:
                    state["lives"] = 0
                if state["lives"] == 0:
                    game_over = True
                apple["x"] = random.randint(0, 760)
                apple["y"] = random.randint(-300, -40)
                apple["speed"] = base_speed

    # 3. 画画面
    screen.fill((135, 206, 235))

    pygame.draw.rect(screen, (139, 90, 43), basket)
    for apple in apples:
        pygame.draw.circle(screen, (220, 60, 60), (apple["x"] + 20, apple["y"] + 20), 20)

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
