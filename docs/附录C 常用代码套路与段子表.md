# 附录 C 常用代码套路与段子表

> **什么是套路**
> 套路就是"别人已经验证过、你改改名字就能用"的写法。
> **什么是段子**
> 段子就是"看起来很对，一运行就翻车"的写法。笑完记住，下次别踩。

## 一、常用代码套路

### 1. 收一个数字（带保险丝）

```python
try:
    number = int(input("请输入一个整数："))
except ValueError:
    print("这不是一个整数。")
```

`input` 收回来的是字符串，`int()` 可能失败，所以用 `try / except` 兜住。

### 2. 累加：把一串数加起来

```python
total = 0
for x in [1, 2, 3, 4]:
    total = total + x
print(total)
```

先准备一个 0，再让每个数都加进去。

### 3. 计数：数一数有几个

```python
count = 0
for score in [90, 55, 72, 60]:
    if score >= 60:
        count = count + 1
print(count)
```

满足条件就加 1，不满足就跳过。

### 4. 打擂台：找最大或最小

```python
numbers = [3, 9, 2, 7]
biggest = numbers[0]

for x in numbers:
    if x > biggest:
        biggest = x

print(biggest)
```

先让第一个数当擂主，后面谁更大谁上台。

### 5. 交换两个变量

```python
a = 3
b = 5
a, b = b, a
print(a, b)
```

不用第三个杯子，Python 可以同时交换。

### 6. 遍历列表

```python
fruits = ["苹果", "香蕉", "橙子"]

for fruit in fruits:
    print(fruit)
```

需要下标时：

```python
for i in range(len(fruits)):
    print(i, fruits[i])
```

### 7. 遍历字典

```python
scores = {"小红": 90, "小明": 85}

for name, score in scores.items():
    print(name, score)
```

`.items()` 一次取出"键和值"。

### 8. 列表去重（保留原来的顺序）

```python
numbers = [3, 1, 3, 2, 1]
unique = []

for x in numbers:
    if x not in unique:
        unique.append(x)

print(unique)
```

只留第一次出现的；如果不在乎顺序，也可以 `list(set(numbers))`。

### 9. 把一句话拆开，再拼回去

```python
text = "苹果,香蕉,橙子"
words = text.split(",")
print(words)

result = "-".join(words)
print(result)
```

`split` 是剪刀，`join` 是胶水。

### 10. 函数模板：收材料，交结果

```python
def add(a, b):
    result = a + b
    return result


print(add(2, 3))
```

`return` 是交作业；只 `print` 不 `return`，外面拿不到结果。

### 11. 类模板：属性 + 方法

```python
import pygame


class Apple:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move(self):
        self.y = self.y + 1

    def draw(self, screen):
        pygame.draw.circle(screen, (220, 60, 60), (self.x, self.y), 20)
```

`__init__` 做出厂设置，`self` 指当前这个对象。

### 12. pygame 主循环模板

```python
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # 1. 更新状态
    # 2. 清屏
    screen.fill((135, 206, 235))
    # 3. 画东西
    # 4. 翻页
    pygame.display.flip()
    # 5. 控制速度
    clock.tick(60)

pygame.quit()
```

顺序记牢：**先更新，再清屏，再画，再翻页，最后限速。**

### 13. 碰撞检测模板

```python
if basket.rect.colliderect(apple.rect()):
    state["score"] = state["score"] + apple.value
    apple.reset(base_speed)
```

两个矩形重叠才算碰到；`rect` 是方法，记得加括号。

### 14. 状态开关与关卡模板

```python
state = {"score": 0, "lives": 3, "level": 1, "caught": 0}
game_over = False
win = False

if state["lives"] == 0:
    game_over = True

if state["caught"] >= 5:
    state["level"] = state["level"] + 1
    state["caught"] = 0
```

状态字典管数据，两个开关管"游戏停没停"。

### 15. 异常处理模板

```python
try:
    a = int(input("第一个数："))
    b = int(input("第二个数："))
    result = a / b
except ValueError:
    print("请输入数字！")
except ZeroDivisionError:
    print("除数不能为 0！")
else:
    print("结果：", result)
finally:
    print("这一轮结束")
```

`except` 从具体到通用；`else` 没出错才走；`finally` 一定走。

## 二、段子表：看起来很对，其实很坑

| # | 看起来对的写法 | 实际结果 | 正确写法 | 一句话点评 |
| --- | --- | --- | --- | --- |
| 1 | `if score = 60:` | `SyntaxError: invalid syntax`（还会提示你是不是想写 `==`） | `if score == 60:` | 一个等号是放东西，两个等号才是比一比 |
| 2 | `"5" + 3` | `TypeError: can only concatenate str (not "int") to str` | `int("5") + 3` 或 `"5" + str(3)` | 字符串和数字先统一类型 |
| 3 | `age = input("年龄：")` 后 `age + 1` | `TypeError: can only concatenate str (not "int") to str` | `age = int(input("年龄："))` | `input` 收回来的是字，不是数 |
| 4 | `range(1, 5)` 想取 1 到 5 | 只取到 1、2、3、4 | `range(1, 6)` | `range` 包左不包右 |
| 5 | `a = [1, 2, 3]`，`b = a`，再改 `b[0]` | `a` 也变成 `[9, 2, 3]` | `b = a[:]` | 两个标签贴在同一列火车上 |
| 6 | `a = [3, 1, 2]`，`a = a.sort()` | `a` 变成 `None` | `a.sort()` | `sort()` 原地排序，不交新列表 |
| 7 | `for x in nums: nums.remove(x)` | 看似删光，实际只删掉一部分 | `for x in nums[:]: nums.remove(x)` | 边遍历边删，队伍会乱 |
| 8 | `def add(a, b): print(a + b)`，再 `x = add(1, 2)` | 屏幕打印 3，但 `x` 是 `None` | `return a + b` | `print` 是喊出来，`return` 是交作业 |
| 9 | `def f(): total = total + 1` | `UnboundLocalError` | 加 `global total`，或把 `total` 当参数 | 函数里的盒子默认是局部的 |
| 10 | 字典里没有 `age`，却写 `d["age"]` | `KeyError: 'age'` | `d.get("age", 0)` | 先问在不在，再拿 |
| 11 | `s = {1, 2, 3}`，再写 `s[0]` | `TypeError: 'set' object is not subscriptable` | `for x in s`，或 `list(s)[0]` | 集合没有排队，不按位置取 |
| 12 | 元组 `t = (1, 2)`，再写 `t[0] = 9` | `TypeError: 'tuple' object does not support item assignment` | 改成列表，或重新造元组 | 元组是封好的箱子 |
| 13 | 字符串 `s = "abc"`，再写 `s[0] = "x"` | `TypeError: 'str' object does not support item assignment` | `"x" + s[1:]` | 字符串只能造新的 |
| 14 | `class Cat:` 里写 `def speak():`，再 `Cat().speak()` | `TypeError: Cat.speak() takes 0 positional arguments but 1 was given` | `def speak(self):` | 方法第一个参数是 `self` |
| 15 | `def __init__(self, x): x = x` | `AttributeError: 'Apple' object has no attribute 'x'` | `self.x = x` | 材料要放进对象自己的抽屉 |
| 16 | `pygame.draw.circle(screen, (300, 0, 0), ...)` | `ValueError: invalid color argument` | `(255, 0, 0)` | RGB 每个数都在 0—255 |
| 17 | `rect.colliderect(apple.rect)` | `TypeError: Invalid rect, all 4 fields must be numeric` | `rect.colliderect(apple.rect())` | `rect` 是方法，要加括号 |
| 18 | 先 `except Exception`，后 `except ZeroDivisionError` | 只打印"通用错误"，后面的分支永远轮不到 | 具体错误放前面，`Exception` 放最后 | 具体在前，兜底在后 |
| 19 | 金苹果也写 `score = score + 1` | 金苹果只加 1 分 | `score = score + apple.value` | 别把分值写死 |
| 20 | 先画苹果，再 `screen.fill(...)` | 画面被底色盖掉 | `fill` 放在画东西之前 | 先铺底色，再贴东西 |
| 21 | `while True:` 里没有 `break` | 程序卡住，窗口关不掉 | 加 `break`，或写清退出条件 | 死循环要留出口 |
| 22 | `for i in range(5):` 想打印 1—5 | 打印 0—4 | `for i in range(1, 6):` | `range` 默认从 0 开始 |
| 23 | `[1, 2] + 3` | `TypeError: can only concatenate list (not "int") to list` | `[1, 2] + [3]` 或 `append(3)` | 列表只能和列表相加 |
| 24 | `"abc".append("d")` | `AttributeError: 'str' object has no attribute 'append'` | `"abc" + "d"` | 字符串没有 `append`，列表才有 |

## 三、遇到什么，用哪招

| 想做的事 | 用哪个套路 |
| --- | --- |
| 收一个数字，怕输错 | `try + int(input())` |
| 把一串数加起来 | 累加器 |
| 数满足条件的有几个 | 计数器 |
| 找最大、最小 | 打擂台 |
| 交换两个变量 | `a, b = b, a` |
| 列表去重 | `not in` + `append`，或 `set` |
| 一句话拆成词 | `split` |
| 词再拼成一句话 | `join` |
| 做一个小游戏 | pygame 主循环 + 类 + 状态字典 |
| 判断接住没有 | `colliderect` |
| 程序出错不崩 | `try / except` |

## 四、三句口诀

1. **输入 → 处理 → 输出**：先想清楚这三步，再写代码。
2. **先更新，再画**：游戏里顺序反了，画面就会骗人。
3. **具体在前，兜底在后**：`except` 和判断都按这个顺序。
