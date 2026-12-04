# 第36讲 继承：从通用图纸改出新图纸

class Apple:
    def __init__(self, x, y, speed):
        self.x = x
        self.y = y
        self.speed = speed
        self.value = 1
        self.color = "红色"
        self.radius = 20

    def move(self):
        self.y = self.y + self.speed

    def reset(self):
        self.y = -40

    def draw(self):
        return f"{self.color}苹果：{self.value} 分，半径 {self.radius}"


class GoldenApple(Apple):
    def __init__(self, x, y, speed):
        super().__init__(x, y, speed)
        self.value = 3
        self.color = "金色"
        self.sparkle_level = 5

    def draw(self):
        return f"{self.color}苹果：{self.value} 分，闪光等级 {self.sparkle_level}"

    def shine(self):
        return "金苹果闪闪发光！"


red_apple = Apple(100, 0, 3)
golden_apple = GoldenApple(200, 0, 4)

print("父类对象：", red_apple.draw())
print("子类对象：", golden_apple.draw())
print("子类继承的 x：", golden_apple.x)
golden_apple.move()
print("调用继承的 move 后，y =", golden_apple.y)
print("子类新增方法：", golden_apple.shine())
print("金苹果是一种苹果：", isinstance(golden_apple, Apple))
print("普通苹果的分值仍是：", red_apple.value)

apples = [
    red_apple,
    golden_apple,
    Apple(300, 0, 5),
]
for apple in apples:
    apple.move()
    print("统一调用：", apple.draw())

golden_apple.reset()
print("调用继承的 reset 后，金苹果 y =", golden_apple.y)
