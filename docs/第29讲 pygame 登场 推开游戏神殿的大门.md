# 第29讲 pygame 登场 推开游戏神殿的大门

> **本篇目标**
> 学完这一讲，你能做到三件事：
> 1. 我能安装并导入 pygame，打开一个窗口、设置标题，并正常关闭它。
> 2. 我能说清游戏主循环的三件事：**看输入 → 更新状态 → 画画面**。
> 3. 我能用 `fill`、`draw.circle`、`draw.rect` 画出"代码岛的清晨"。
>
> **预计用时**：25 分钟　|　**准备**：28 的项目做完；电脑上能正常运行 Python

## 从一个问题开始

用 turtle 画画，海龟画完就停在那里，窗口也不怎么理你。

可游戏不一样：

- 窗口要一直开着；
- 画面每秒钟要重画很多次；
- 你按键盘、点关闭按钮，它都要立刻知道。

这些事情，用 `print` 和 `input` 做不到。我们需要一个专门做游戏的工具箱。

它的名字叫 **pygame**。

![配图：游戏主循环三环](../配图/游戏主循环三环.png)

> 🖼️ **配图**：`游戏主循环三环.png`——三个环首尾相接：看输入、更新状态、画画面，转一圈就是一帧。

## 原来是这么回事：一秒钟翻 60 页的动画书

你翻过动画书吗？每一页只差一点点，快速翻动，画里的小人就动起来了。

游戏也是这么做的：

- 画一页 → 给你看 → 马上画下一页；
- 一秒钟翻 60 页，你就觉得画面是连续的。

每一页，叫一**帧**（frame）。让"翻页"不停发生的那个循环，叫**游戏主循环**。

![配图：一帧一帧翻动画书](../配图/一帧一帧翻动画书.png)

> 🖼️ **配图**：`一帧一帧翻动画书.png`——左边一本翻开的动画书，每页的小球位置差一点点；右边游戏窗口里的画面，就是其中一页。

每一帧只做三件事：

1. **看输入**：有没有人点关闭？有没有人按键？
2. **更新状态**：位置、分数、生命值要不要变？
3. **画画面**：擦掉旧画面，把新画面画上去，再翻给你看。

这一讲我们先把"看输入"和"画画面"跑通；"更新状态"留到第30讲，让小球真正动起来。

### pygame 是什么

pygame 是一个专门做游戏的工具箱，里面装好了：

- 窗口：`display`
- 图形：`draw`
- 图片：`image`
- 键盘和鼠标：`event`、`key`
- 时间与速度：`time.Clock`

我们不用自己造轮子，拿来就能用。

### 先安装

在命令行里输入：

```
py -m pip install pygame
```

装好后，用两行代码检查：

```python
import pygame
print(pygame.version.ver)
```

能看到版本号（例如 `2.6.1`），就说明装好了。

> **装不上怎么办？** 先看你的 Python 版本。pygame 2.6.1 对最新的 Python 3.14 还没有现成安装包，可以改用 Python 3.13：`py -3.13 -m pip install pygame`。如果提示找不到 `py`，就把命令里的 `py` 换成 `python`。

> **特别注意**：你的程序文件千万不要命名为 `pygame.py`，否则 Python 会先导入你自己的文件，而不是真正的 pygame。

## 第一步：打开一个窗口

```python
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("代码岛的清晨")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
```

运行后，会出现一个 800×600 的黑色窗口。点右上角的关闭按钮，窗口就会关掉。

逐行看：

- `pygame.init()`：把工具箱打开。
- `set_mode((800, 600))`：造一张 800 宽、600 高的"纸"，也就是窗口。
- `set_caption(...)`：给窗口起个名字。
- `while running:`：游戏主循环，只要 `running` 是 `True`，就一直转。
- `pygame.event.get()`：把这一瞬间发生的所有事件收进来。
- `event.type == pygame.QUIT`：有人点了关闭按钮。
- `pygame.quit()`：循环结束后，把工具箱收好。

**没有事件循环，窗口就会"卡死"，点关闭也没反应。**

这个最小窗口的循环转得飞快，先别急，第五步会给它装一个"限速器"。

在 pygame 里，这张"纸"有个正式名字，叫 **Surface**（表面）。窗口是一张 Surface，以后加载的图片也是一张 Surface。

## 第二步：认识屏幕坐标

turtle 的坐标原点在画布中心，y 轴向上。

pygame 正好相反：

- 原点 `(0, 0)` 在窗口**左上角**；
- x 往右变大；
- y 往**下**变大。

![配图：pygame屏幕坐标系_左上角原点](../配图/pygame屏幕坐标系_左上角原点.png)

> 🖼️ **配图**：`pygame屏幕坐标系_左上角原点.png`——窗口左上角是原点 `(0, 0)`，红色箭头向右表示 x 增大，向下表示 y 增大。

所以：

- `(0, 0)`：左上角
- `(800, 0)`：右上角
- `(0, 600)`：左下角
- `(800, 600)`：右下角

想让圆出现在窗口正中间，就写 `(400, 300)`。

## 第三步：上色，画一个圆

窗口默认是黑色的。先给它刷一层天空蓝：

```python
screen.fill((135, 206, 235))
```

颜色用三个数字表示：**红、绿、蓝**，每个都在 0—255 之间。

| 颜色 | 写法 |
| --- | --- |
| 红 | `(255, 0, 0)` |
| 绿 | `(0, 255, 0)` |
| 蓝 | `(0, 0, 255)` |
| 白 | `(255, 255, 255)` |
| 黑 | `(0, 0, 0)` |
| 天空蓝 | `(135, 206, 235)` |

然后画太阳：

```python
pygame.draw.circle(screen, (255, 220, 0), (650, 100), 60)
```

四个参数，按顺序读：

1. `screen`：画在哪张纸上。
2. `(255, 220, 0)`：什么颜色。
3. `(650, 100)`：圆心在哪里。
4. `60`：半径多大。

**颜色要用一对括号包住三个数，圆心要用一对括号包住两个数。**

和 turtle 画圆比一比：

| | turtle | pygame |
| --- | --- | --- |
| 原点 | 画布中心 | 窗口左上角 |
| y 方向 | 向上 | 向下 |
| 画圆 | `circle(半径)` | `draw.circle(纸, 颜色, 圆心, 半径)` |
| 窗口 | 画完就停 | 主循环一直翻页 |

同一个圆，turtle 说"以海龟为中心画"，pygame 说"在这张纸的这个坐标画"。

最后，把画好的纸翻给你看：

```python
pygame.display.flip()
```

**不写 `flip()`，你画的东西都还在纸的背面，窗口看起来还是黑的。**

## 第四步：画草地和白云

草地是一个长方形：

```python
pygame.draw.rect(screen, (100, 200, 120), (0, 450, 800, 150))
```

`rect` 的第三个参数是 `(x, y, 宽, 高)`：

- 从 `(0, 450)` 开始；
- 宽 800，高 150；
- 正好铺满窗口底部。

白云用三个圆叠在一起：

```python
pygame.draw.circle(screen, (255, 255, 255), (180, 120), 40)
pygame.draw.circle(screen, (255, 255, 255), (220, 110), 50)
pygame.draw.circle(screen, (255, 255, 255), (260, 120), 40)
```

三个白圆挨在一起，看起来就像一朵云。

## 第五步：控制翻页速度

如果主循环转得太快，电脑会一直满负荷工作。用 `Clock` 给它定个速度：

```python
clock = pygame.time.Clock()
```

在循环最后加一句：

```python
clock.tick(60)
```

`60` 表示"每秒最多翻 60 页"，也就是 **60 FPS**（Frames Per Second，每秒帧数）。

**`tick(60)` 让循环慢下来，电脑才不会一直狂转。**

## 完整程序：代码岛的清晨

```python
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
```

运行后，你会看到一个天蓝色的窗口：右上角一轮黄色的太阳，左上角一朵白云，底部一片绿色的草地。点右上角关闭按钮，程序正常退出。

![配图：第29讲_pygame清晨场景](../配图/第29讲_pygame清晨场景.png)

> 🖼️ **运行截图**：`第29讲_pygame清晨场景.png`——800×600 窗口：天空蓝背景、黄色太阳、白色云朵、绿色草地。

## 🔍 发现了吗

1. 一个 pygame 程序的基本顺序是：`init()` → 建窗口 → 主循环 → `quit()`。
2. 主循环每一帧做三件事：**看输入 → 更新状态 → 画画面**。
3. pygame 的坐标原点在**左上角**，x 向右、y 向下。
4. 颜色是三个 0—255 的数组成的元组：`(红, 绿, 蓝)`。
5. `flip()` 把画好的画面翻给你看；不写就看不到。
6. `clock.tick(60)` 控制每秒最多画 60 帧。
7. 点关闭按钮会产生 `QUIT` 事件；没有事件循环，窗口会卡死。

## ⚠️ 报错博物馆：本讲两个高频坑

**一、颜色少写了一个数**

```python
screen.fill((135, 206))
```

```
ValueError: invalid color argument
```

颜色必须是三个数：红、绿、蓝。少一个都不行。

**二、圆心的坐标没有用一对括号包起来**

```python
pygame.draw.circle(screen, (255, 220, 0), 650, 100, 60)
```

```
TypeError: center argument must be a pair of numbers
```

圆心必须是"一对数字"，也就是 `(650, 100)`。写成四个分开的参数，pygame 就不知道哪个是 x、哪个是 y。

**还有一个不报错的坑：** 忘记写 `pygame.display.flip()`。程序不报错，但窗口一直是黑的，或者画面不更新。**窗口没反应时，先检查 `flip()`。**

## ✏️ 闯关挑战

### ⭐ 基础

**第 1 题**　把窗口改成 1000×700，标题改成"我的游戏"。

<details><summary>参考答案</summary>

```python
screen = pygame.display.set_mode((1000, 700))
pygame.display.set_caption("我的游戏")
```

宽和高写进元组里，顺序是"先宽后高"。

</details>

**第 2 题**　把太阳改成红色，半径改成 100。

<details><summary>参考答案</summary>

```python
pygame.draw.circle(screen, (255, 0, 0), (650, 100), 100)
```

把颜色改成 `(255, 0, 0)`，把最后一个参数 `60` 改成 `100`。

</details>

### ⭐⭐ 提升

**第 3 题**　在草地上画一棵树：棕色树干用 `rect`，绿色树冠用三个圆。

<details><summary>参考答案</summary>

```python
# 树干
pygame.draw.rect(screen, (139, 90, 43), (380, 450, 40, 100))
# 树冠
pygame.draw.circle(screen, (60, 160, 80), (400, 430), 60)
pygame.draw.circle(screen, (60, 160, 80), (360, 450), 45)
pygame.draw.circle(screen, (60, 160, 80), (440, 450), 45)
```

先画树干，再画树冠，后画的会盖住先画的。

</details>

**第 4 题**　画一个红绿灯：深灰色长方形灯箱，里面竖着三个圆——红、黄、绿。

<details><summary>参考答案</summary>

```python
# 灯箱
pygame.draw.rect(screen, (60, 60, 60), (60, 200, 80, 220))
# 三个灯
pygame.draw.circle(screen, (255, 0, 0), (100, 240), 25)
pygame.draw.circle(screen, (255, 220, 0), (100, 310), 25)
pygame.draw.circle(screen, (0, 200, 0), (100, 380), 25)
```

三个圆的 x 都是 100，y 分别增加 70，就竖着排好了。

</details>

### ⭐⭐⭐ 挑战

**第 5 题**　用 `for` 循环，在窗口中间横着画 5 个圆，每个圆间隔 150。

<details><summary>参考答案</summary>

```python
for i in range(5):
    x = 100 + i * 150
    pygame.draw.circle(screen, (255, 255, 255), (x, 300), 50)
```

`i` 从 0 到 4，`x` 依次是 100、250、400、550、700。

</details>

**第 6 题**　用双层 `for` 循环画一个 4×4 的方格棋盘，相邻格子颜色一深一浅。

<details><summary>参考答案</summary>

```python
size = 80

for row in range(4):
    for col in range(4):
        x = col * size
        y = 200 + row * size

        if (row + col) % 2 == 0:
            color = (255, 255, 255)
        else:
            color = (80, 80, 80)

        pygame.draw.rect(screen, color, (x, y, size, size))
```

`row + col` 是偶数画白色，是奇数画深灰色；一格 80×80，正好交错开。

</details>

## 🏆 今日徽章：**开窗徽章**

拿到它意味着：你已经能让 Python 打开一个真正的游戏窗口，并且知道每一帧都在重复"看输入 → 更新状态 → 画画面"。

记住：**游戏不是一张画，是一本飞快翻动的动画书。**

## 下集预告

窗口有了，画面也有了，可它还不会动。

下一讲，我们先让小球自己动起来，碰到墙还会反弹；再下一讲，给小球装上方向键"遥控器"。

第30讲：**会动的小球**；第31讲：**键盘控制小球**。
