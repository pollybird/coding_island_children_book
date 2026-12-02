# 第31讲 pygame 实战（下） 键盘控制小球

> **本篇目标**
> 学完这一讲，你能做到三件事：
> 1. 我能用 `pygame.key.get_pressed()` 读取方向键。
> 2. 我能用方向键控制小球上下左右移动，并把它限制在窗口内。
> 3. 我能加载 PNG 图片，用 `convert_alpha()` 和 `blit()` 把角色画到指定位置。
>
> **预计用时**：25 分钟　|　**准备**：第30讲的坐标、速度、反弹；配套素材 `code/小球.png`

## 从一个问题开始

30 的小球会自己弹来弹去，可它完全不听你的话。

你想让它往左，它偏往右；你想让它停下，它根本不理你。

现在给它装一个"遥控器"：

- 按住左方向键，它往左走；
- 按住右方向键，它往右走；
- 松开手，它就停在原地。

要做到这件事，程序每一帧都要问一句：**"现在，哪些键正被按着？"**

![配图：方向键控制_坐标增减](../配图/方向键控制_坐标增减.png)

> 🖼️ **配图**：`方向键控制_坐标增减.png`——四个方向键围成十字，左键让 x 变小，右键让 x 变大，上键让 y 变小，下键让 y 变大。

## 原来是这么回事：按住才动的遥控车

遥控车不会自己跑。你按住前进键，它才走；一松手，它就停。

pygame 里有一个"遥控器接收器"：

```python
keys = pygame.key.get_pressed()
```

它会在这一瞬间，把所有按键的状态收进来。想知道左键有没有被按住，就问：

```python
keys[pygame.K_LEFT]
```

按着是 `True`，没按是 `False`。这和 7 的布尔值、8 讲的 `if` 正好接上。

## 第一步：用方向键改坐标

先不用图片，还是画一个圆：

```python
speed = 5

keys = pygame.key.get_pressed()

if keys[pygame.K_LEFT]:
    x = x - speed
if keys[pygame.K_RIGHT]:
    x = x + speed
if keys[pygame.K_UP]:
    y = y - speed
if keys[pygame.K_DOWN]:
    y = y + speed
```

四个 `if` 各管一个方向：

- 左：x 变小
- 右：x 变大
- 上：y 变小（别忘了 pygame 的 y 往下变大）
- 下：y 变大

**`keys[...]` 是每一帧现问现答的，所以这段代码必须放在主循环里。**

如果放在循环外面，它只在开始时问一次，之后你按什么它都不知道。

## 第二步：别让小球跑出窗口

按住左键不放，x 会一直减，最后变成负数，球就消失了。

给坐标加一道"围墙"（这里半径先用 30）：

```python
radius = 30

if x < radius:
    x = radius
if x > 800 - radius:
    x = 800 - radius

if y < radius:
    y = radius
if y > 600 - radius:
    y = 600 - radius
```

- `x < radius`：球的一半已经出界，把它拉回 `radius`。
- `x > 800 - radius`：右边同理。

这和 30 的"贴住墙"是同一个思路，只是这次不是反弹，而是**停住**。

## 第三步：两种听键盘的方式

pygame 有两种方式知道你有没有按键：

| 方式 | 写法 | 什么时候知道 | 适合 |
| --- | --- | --- | --- |
| 事件 | `for event in pygame.event.get()` 里判断 `KEYDOWN` | 按下的那一瞬间，只通知一次 | 跳跃、发射、按一下触发一次 |
| 按键状态 | `pygame.key.get_pressed()` | 每一帧都可以问"现在按着吗" | 持续移动、按住加速 |

事件写法长这样：

```python
for event in pygame.event.get():
    if event.type == pygame.QUIT:
        running = False
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_SPACE:
            print("发射！")
```

按一下空格，只打印一次；按住不放，也不会连续打印。

**要"按住一直动"，用 `get_pressed()`；要"按一下触发一次"，用事件。**

## 第四步：把圆换成图片

先准备一张图片，放在和程序**同一个文件夹**里，名字叫 `小球.png`。

配套素材在 `code/小球.png`，复制过去即可。

> 运行时，先让终端的工作目录停在"放着 `小球.png` 和 `.py` 的那个文件夹"，否则 Python 会找不到图片。

加载图片只要一行：

```python
player = pygame.image.load("小球.png").convert_alpha()
```

- `image.load("小球.png")`：把图片读进来。
- `convert_alpha()`：保留透明背景。没有它，透明部分可能变成黑色。

再记住图片的宽和高，用来算边界：

```python
width = player.get_width()
height = player.get_height()
```

画图片不用 `draw.circle`，用 `blit`：

```python
screen.blit(player, (x, y))
```

`blit` 就是"把一张贴纸贴到纸上"。

**注意：`(x, y)` 是图片的左上角，不是中心。** 这和画圆不一样：画圆的 `(x, y)` 是圆心。

![配图：透明贴纸_alpha通道](../配图/透明贴纸_alpha通道.png)

> 🖼️ **配图**：`透明贴纸_alpha通道.png`——一张小球贴纸贴在格子背景上，透明部分能看见下面的格子，说明 PNG 的 alpha 通道保留了透明。

## 完整程序：键盘控制小球

```python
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
```

运行后，按住方向键，小球就会跟着走；同时按两个方向键，它还会斜着走；松开手，它就停下。

![配图：第31讲_键盘控制小球](../配图/第31讲_键盘控制小球.png)

> 🖼️ **运行截图**：`第31讲_键盘控制小球.png`——pygame 窗口里有一个带笑脸的橙色小球，停在窗口中间。

## 🔍 发现了吗

1. `pygame.key.get_pressed()` 要放在主循环里，每一帧问一次。
2. `keys[pygame.K_LEFT]` 的结果是 `True` 或 `False`，可以直接放进 `if`。
3. 四个 `if` 互相独立，所以可以同时按两个方向键，走出斜线。
4. 边界判断要把坐标限制在 `0` 到 `窗口大小 - 图片大小` 之间。
5. 按住持续动，用 `get_pressed()`；按一下触发一次，用 `KEYDOWN` 事件。
6. `blit` 的 `(x, y)` 是图片左上角，不是中心。
7. `convert_alpha()` 保留透明背景。

## ⚠️ 报错博物馆：本讲两个高频坑

**一、图片不在程序同一个文件夹**

```python
player = pygame.image.load("小球.png")
```

```
FileNotFoundError: No file '小球.png' found in working directory 'C:\...'
```

报错里的路径，就是程序当时所在的文件夹。把 `小球.png` 放到这个文件夹里，或者写对图片路径。

**二、`blit` 的坐标忘了包成一对括号**

```python
screen.blit(player, x, y)
```

```
TypeError: invalid destination position for blit
```

`blit` 要的是"图片 + 一个坐标对"，应该写 `screen.blit(player, (x, y))`。

**还有一个不报错的坑：** `keys = pygame.key.get_pressed()` 写在主循环外面。程序不报错，但小球怎么按都不动，因为按键状态只读取了最开始那一次。**按键没反应，先看它是不是在循环里。**

## ✏️ 闯关挑战

### ⭐ 基础

**第 1 题**　把速度从 5 改成 10，体验一下"加速"。

<details><summary>参考答案</summary>

```python
speed = 10
```

每帧移动的像素变多，小球跑得更快。

</details>

**第 2 题**　让小球一开始就出现在窗口右下角附近。

<details><summary>参考答案</summary>

```python
x = 650
y = 450
```

图片大小是 96×96，`x` 最多到 `800 - 96 = 704`，`y` 最多到 `600 - 96 = 504`，所以 650 和 450 都在范围内。

</details>

### ⭐⭐ 提升

**第 3 题**　改成"按一下走一步"：每按一次方向键，小球移动 20 像素。

<details><summary>参考答案</summary>

```python
if event.type == pygame.KEYDOWN:
    if event.key == pygame.K_LEFT:
        x = x - 20
    if event.key == pygame.K_RIGHT:
        x = x + 20
    if event.key == pygame.K_UP:
        y = y - 20
    if event.key == pygame.K_DOWN:
        y = y + 20
```

这段代码放在 `for event in pygame.event.get():` 里面。按一下才触发一次，按住不会连续移动。

</details>

**第 4 题**　按住 Shift 时，小球移动得更快。

<details><summary>参考答案</summary>

```python
speed = 5
if keys[pygame.K_LSHIFT]:
    speed = 12
```

每帧先看 Shift 有没有被按住，再决定这一帧的速度。

</details>

### ⭐⭐⭐ 挑战

**第 5 题**　按一下空格键，让小球回到窗口正中间。

<details><summary>参考答案</summary>

```python
if event.type == pygame.KEYDOWN:
    if event.key == pygame.K_SPACE:
        x = 800 // 2 - width // 2
        y = 600 // 2 - height // 2
```

`800 // 2` 是窗口中心，再减去图片宽的一半，图片的中心就对准窗口中心了。

</details>

**第 6 题**　把小球图片缩小一半再显示。

<details><summary>参考答案</summary>

```python
player = pygame.image.load("小球.png").convert_alpha()
player = pygame.transform.scale(player, (48, 48))
width = player.get_width()
height = player.get_height()
```

`pygame.transform.scale(图片, (宽, 高))` 是现成玩具，作用是把图片缩放到指定大小；缩放后要重新取宽高。

</details>

## 🏆 今日徽章：**遥控徽章**

拿到它意味着：你能读取键盘状态，用方向键控制角色移动，还能把一张带透明背景的图片贴到窗口里。

记住：**按住才动，松开就停；`get_pressed()` 每一帧都在问"现在按着吗"。**

## 下集预告

小球能听指挥了，可游戏还差最后几块拼图：

- 苹果从天上掉下来，怎么判断篮子接住了？
- 接住加分、漏掉扣血，分数怎么画到屏幕上？
- 球越来越多、越来越快，游戏怎么越来越难？

第32讲：**接住一个球**；第33讲：**完整接苹果**。
