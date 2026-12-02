# 第30讲 pygame 实战（上） 会动的小球

> **本篇目标**
> 学完这一讲，你能做到三件事：
> 1. 我能说清"动起来"就是每一帧把坐标改一点点。
> 2. 我能用速度变量让小球沿 x、y 两个方向移动。
> 3. 我能写出碰到四面墙会反弹的小球。
>
> **预计用时**：25 分钟　|　**准备**：29 的 pygame 窗口、主循环、坐标和 `tick(60)` 在手

## 从一个问题开始

29 我们画了一个太阳，它一直待在原地。

现在想让一个球动起来，从左边跑到右边，碰到墙再弹回来。

球不会自己长腿，它只是屏幕上的一个圆。要让它"动"，只能做一件事：

> **每一帧，把圆心的坐标改一点点，然后重新画一遍。**

改一次，球挪一小步；一秒改 60 次，看起来就像在跑。

![配图：小球逐帧移动_三个位置](../配图/小球逐帧移动_三个位置.png)

> 🖼️ **配图**：`小球逐帧移动_三个位置.png`——同一个球在三个连续位置，每次只往右挪一小段，箭头表示移动方向。

## 原来是这么回事：每帧迈一小步

把小球想成跑道上的运动员：

- 每一帧，他向前迈一步；
- 主循环不停喊"再迈一步"；
- 一步很小，但一秒迈 60 步，看起来就跑起来了。

所以动画的秘密不是"让球飞"，而是**反复改坐标**。

这一讲只做三件事：

1. 让 x 每帧加一点。
2. 加上 y，让球斜着走。
3. 碰到墙，把速度反过来。

## 第一步：让 x 每帧加 3

先画一个不动的球：

```python
x = 100
y = 300

pygame.draw.circle(screen, (255, 140, 60), (x, y), 30)
```

想让它动，就把"改坐标"放进主循环：

```python
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    x = x + 3

    screen.fill((135, 206, 235))
    pygame.draw.circle(screen, (255, 140, 60), (x, y), 30)
    pygame.display.flip()

    clock.tick(60)
```

顺序很重要：

1. `x = x + 3`：先改坐标。
2. `screen.fill(...)`：把上一帧的球擦掉。
3. `draw.circle(...)`：在新坐标画球。
4. `flip()`：把新画面翻给你看。

**先更新，再画。** 如果顺序反了，你画的永远是上一帧的位置。

## 第二步：把 3 装进速度变量

每次都写 `x + 3`，想改成 5 就要到处改。给它起个名字：

```python
speed_x = 3

x = x + speed_x
```

- `speed_x = 3`：每帧往右 3 像素。
- `speed_x = 10`：跑得更快。
- `speed_x = -3`：往左跑。

速度的正负号，就是方向。

## 第三步：加上 y，斜着走

再给 y 一个速度：

```python
speed_y = 2

x = x + speed_x
y = y + speed_y
```

现在球每帧往右 3、往下 2，走出一条斜线。

如果不管它，球很快就会跑出窗口，再也看不见。

## 第四步：碰到墙就反弹

窗口宽 800、高 600，球的半径是 30。

球心的活动范围是：

- x 最小 30，最大 `800 - 30 = 770`
- y 最小 30，最大 `600 - 30 = 570`

碰到边界时，把对应的速度**取反**：

```python
if x < 30:
    x = 30
    speed_x = -speed_x
elif x > 770:
    x = 770
    speed_x = -speed_x
```

为什么要先写 `x = 30`？

如果球已经冲到 25，只把速度改成负数，下一帧它还在墙外，又会被判定"碰墙"，速度再翻一次，球就卡在墙边来回抖。**先把它贴回墙上，再让它往回走。**

上下墙同理：

```python
if y < 30:
    y = 30
    speed_y = -speed_y
elif y > 570:
    y = 570
    speed_y = -speed_y
```

**`speed = -speed` 就是反弹的全部秘密。**

## 完整程序：四面弹跳的小球

```python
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
```

运行后，橙色小球会斜着穿过窗口，碰到哪面墙就从哪面墙弹回来。

### 每一帧，坐标到底变了多少

（第 0 行是还没开始动的时候）

| 帧 | x | y |
| --- | --- | --- |
| 0 | 100 | 100 |
| 1 | 103 | 102 |
| 2 | 106 | 104 |
| 3 | 109 | 106 |
| 4 | 112 | 108 |

一秒 60 帧，x 每帧加 3，所以小球一秒大约横着走 `60 × 3 = 180` 像素。

**速度不是"一秒走多少"，是"一帧走多少"。** 帧率变了，实际速度也会变。

## 🔍 发现了吗

1. 动画 = 每一帧改一点坐标，再重新画。
2. 顺序是**先更新状态，再画画面**。
3. `screen.fill()` 负责擦掉上一帧；不擦就会留下残影。
4. `speed_x` 的正负决定左右，`speed_y` 的正负决定上下。
5. 碰墙时 `speed = -speed`，方向立刻反过来。
6. 先让球贴住墙，再反向，球才不会卡在墙边抖。
7. `clock.tick(60)` 决定一秒钟翻多少帧；速度是按"每帧"算的。

## ⚠️ 报错博物馆：本讲两个高频坑

**一、速度变量名拼错**

```python
speed_x = 3
x = x + speedx
```

```
NameError: name 'speedx' is not defined. Did you mean: 'speed_x'?
```

`speedx` 和 `speed_x` 差了一个下划线，Python 就不认识了。报错里的 `Did you mean` 是在提醒你：是不是想写 `speed_x`？

**二、只写了算式，没有放回盒子**

```python
x + speed_x
```

这行代码不报错，但什么也没发生。`x + speed_x` 只是算了一下，结果被丢掉了；必须写 `x = x + speed_x`，把新值放回 `x`。

**还有一个不报错的坑：** 忘记写 `screen.fill()`。球不会消失，而是每帧都留下一个印子，最后拖出一条长长的"残影"。**残影不是球变多了，是旧画面没擦掉。**

## ✏️ 闯关挑战

### ⭐ 基础

**第 1 题**　把 `speed_x` 改成 10，看看球快了多少。

<details><summary>参考答案</summary>

```python
speed_x = 10
```

数字越大，每帧挪得越远，球看起来越快。

</details>

**第 2 题**　把球的颜色改成绿色，半径改成 50。

<details><summary>参考答案</summary>

```python
radius = 50
pygame.draw.circle(screen, (60, 180, 90), (x, y), radius)
```

注意：半径变大后，碰墙的边界也要跟着用 `radius` 算，不能写死 30。

</details>

### ⭐⭐ 提升

**第 3 题**　只让球上下移动，不左右移动。

<details><summary>参考答案</summary>

```python
speed_x = 0
speed_y = 3
```

`speed_x = 0` 表示横向每帧走 0 像素，球就只在竖直方向动。

</details>

**第 4 题**　让球沿 45 度斜线移动。

<details><summary>参考答案</summary>

```python
speed_x = 3
speed_y = 3
```

两个方向每帧走的距离一样，走出来的就是 45 度斜线。

</details>

### ⭐⭐⭐ 挑战

**第 5 题**　每碰一次墙，让球的颜色在橙色和紫色之间切换。

<details><summary>参考答案</summary>

```python
bounce_count = 0

# 在每一条碰墙分支里，反向的同时加一句：
bounce_count = bounce_count + 1

# 画球之前，根据碰墙次数选颜色：
if bounce_count % 2 == 0:
    color = (255, 140, 60)
else:
    color = (160, 100, 220)

pygame.draw.circle(screen, color, (x, y), radius)
```

左右上下四条碰墙分支都要加 `bounce_count = bounce_count + 1`。碰一次加一，`% 2` 判断奇偶：偶数橙色，奇数紫色。

</details>

**第 6 题**　再增加一个小球，让两个球各自弹跳。

<details><summary>参考答案</summary>

```python
x = 100
y = 100
speed_x = 3
speed_y = 2

x2 = 600
y2 = 400
speed_x2 = -4
speed_y2 = 3
```

两个球各用一套变量，各自更新、各自判碰墙、各自画圆：

```python
x = x + speed_x
y = y + speed_y
x2 = x2 + speed_x2
y2 = y2 + speed_y2

if x < radius or x > 800 - radius:
    speed_x = -speed_x
if y < radius or y > 600 - radius:
    speed_y = -speed_y
if x2 < radius or x2 > 800 - radius:
    speed_x2 = -speed_x2
if y2 < radius or y2 > 600 - radius:
    speed_y2 = -speed_y2

screen.fill((135, 206, 235))
pygame.draw.circle(screen, (255, 140, 60), (x, y), radius)
pygame.draw.circle(screen, (100, 180, 255), (x2, y2), radius)
```

两个球还能勉强写；如果有 10 个球，变量就乱成一团了。这个问题，第34讲会用"类"来解决。

上面的碰墙判断为了简短，省略了"先贴墙"的两行；正式写的时候，请按正文补上 `x = radius` 这类贴墙动作。

</details>

## 🏆 今日徽章：**弹跳徽章**

拿到它意味着：你知道动画就是"每帧改坐标"，也会用 `speed = -speed` 让小球碰墙反弹。

记住：**球不会自己动，是主循环一帧一帧把它挪过去的。**

## 下集预告

小球会自己跑了，可它不听你的话。

下一讲，我们给小球装一个"遥控器"：按住方向键，它才动；松开手，它就停。

第31讲：**键盘控制小球**。
