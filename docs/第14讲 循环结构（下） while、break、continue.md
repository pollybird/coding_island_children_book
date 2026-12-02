# 第14讲 循环结构（下） while、break、continue

> **本篇目标**
> 学完这一讲，你能做到三件事：
> 1. 我能用 `while 条件:` 写"不知道要转几圈"的循环，并保证条件最终会变成 `False`。
> 2. 我能用 `break` 踩刹车、`continue` 跳一站，说清两者到底差在哪。
> 3. 我能做出《猜数字·完整对战版》，并用哨兵值 `-1` 结束一串输入。
>
> **预计用时**：30 分钟　|　**准备**：第13讲的 `for`、第12讲的 `if` 和 `random` 在手

## 从一个问题开始

第13讲的 `for` 很好用，但它有一个前提：**你事先知道要转几圈。**

跑 4 圈、画 36 条线、数到 100——这些次数都是确定的，`range` 一写，程序就知道什么时候停。

可第12讲的猜数字不是这样：

> 你根本不知道要猜几次。可能一次就中，也可能猜十次。

这时候 `for` 傻眼了：它不知道该写 `range(几)`。

于是 Python 给了我们第二种循环：`while`。它不看次数，只看条件。

## 原来是这么回事：`while` 是"只要……就一直……"

看这段倒计时：

```python
count = 5

while count > 0:
    print(count)
    count = count - 1

print("发射！")
```

输出：

```
5
4
3
2
1
发射！
```

`while` 的规则只有一句：

> **每一轮开始前，先检查条件。条件为 `True`，就执行缩进的循环体；为 `False`，就退出循环。**

拆开看，它由三部分组成：

```python
count = 5              # ① 出发前：准备一个变量
while count > 0:       # ② 每一轮：检查条件
    print(count)       # ③ 循环体：条件成立时做的事
    count = count - 1  # ④ 关键：让条件慢慢变得不成立
```

**第 ④ 步是 `while` 的命门。** 每一轮把 `count` 减 1，它才会从 5 走到 0，条件才会变成 `False`，循环才会停。

如果忘了写 `count = count - 1`，`count` 永远是 5，条件永远成立——程序就会一直打印 5，停不下来。这就是**死循环**。

## `for` 还是 `while`：看你知道不知道次数

| 任务 | 用谁 | 理由 |
| --- | --- | --- |
| 跑 4 圈 | `for i in range(4)` | 事先知道跑 4 次 |
| 画 36 条线 | `for i in range(36)` | 事先知道画 36 次 |
| 猜数字，直到猜对 | `while` | 不知道要猜几次 |
| 输入分数，直到 `-1` 结束 | `while` | 不知道要输几个 |
| 游戏主循环，直到玩家退出 | `while True` | 不知道要玩多久 |

一句话：

> **`for` 数着圈数跑，`while` 盯着条件跑。**

能用 `for` 的时候优先用 `for`，因为它更不容易写成死循环。只有"次数真的说不准"时，才请 `while` 出场。

## 死循环：是事故，也是工具

先看事故现场：

```python
n = 5

while n > 0:
    print(n)      # ❌ 没有改变 n，条件永远成立
```

屏幕上会无限刷 `5`。这时候别慌，按编辑器里的停止按钮（通常是红色方块），或者按 `Ctrl + C`。

**检查死循环，只问一句：循环体里，有没有什么东西让条件慢慢变成 `False`？**

但死循环不总是坏事。游戏的主循环就是故意"永远转"的：

```python
while True:
    command = input("输入 quit 退出：")

    if command == "quit":
        break

    print("你输入了：", command)
```

`while True` 的条件永远成立，所以它需要一个"紧急出口"——`break`。玩家输入 `quit`，`break` 一按，循环立刻结束。

![配图：游戏主循环三环](../配图/游戏主循环三环.png)

> 🖼️ **配图**：`游戏主循环三环.png`——游戏主循环"看 → 想 → 画 → 再看"，一圈接一圈，直到玩家退出。

## `break` 和 `continue`：公交车两站

`break` 和 `continue` 都只能用在循环里，但它们的脾气完全不同。

### `break`：踩刹车，整个循环结束

```python
for i in range(1, 6):
    if i == 3:
        break
    print(i)
```

输出：

```
1
2
```

走到 `i == 3`，`break` 一踩，**整个循环立刻结束**，后面的 4、5 都不再执行。

### `continue`：这站不停，下一轮继续

```python
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
```

输出：

```
1
2
4
5
```

走到 `i == 3`，`continue` 只是**跳过这一轮剩下的代码**，然后回到循环开头，继续下一轮。所以 3 没被打印，4、5 照常。

![配图：公交车站的_break_与_continue](../配图/公交车站的_break_与_continue.png)

> 🖼️ **配图**：`公交车站的_break_与_continue.png`（已更新）——左边 `break` 是公交车到终点、乘客下车，整段旅程结束；右边 `continue` 是公交车经过站台但不停车，这一站跳过，车继续往前开。

**两个容易混的点：**

1. `break` / `continue` 虽然写在 `if` 里面，但它们管的是**循环**，不是 `if`。`break` 跳出的是整个循环，不是跳出这个 `if`。
2. 它们只影响**最近的一层**循环。如果循环里还套着循环，`break` 只跳出里面那一层（第33讲做接球游戏时会遇到）。

**在 `while` 里用 `continue` 要特别小心：** 别把"让条件变化"的那一行跳过去了，否则条件永远不变，直接死循环。

## 哨兵值：用 `-1` 说"我输完了"

有时候，我们不知道用户要输入几个数。比如统计全班的分数，总不能让程序问"你们班有几个人"。

这时候可以约定一个**哨兵值**：一个不可能出现在真实数据里的数，专门用来喊停。

```python
total = 0

while True:
    score = int(input("请输入分数（输入 -1 结束）："))

    if score == -1:
        break

    total = total + score

print("总分是：", total)
```

`-1` 不是分数，它是暗号："没有更多了，收工。"

**为什么选 `-1`？** 因为考试分数不可能是负数。如果数据里可能出现 `-1`，就得换一个绝对不会出现的值当哨兵。

## 🏆 作品时间：《猜数字·完整对战版》

把第12讲的 `if`、第13讲的计数器，和今天的 `while` 拼在一起：

```python
import random

secret = random.randint(1, 100)
tries = 0

while True:
    guess = int(input("猜一个 1 到 100 的数字："))
    tries = tries + 1

    if guess == secret:
        print(f"猜对了！你一共用了 {tries} 次。")
        break
    elif guess > secret:
        print("偏大了，再试试～")
    else:
        print("偏小了，再试试～")

print(f"偷偷告诉你，答案是 {secret}。")
```

跑一次，可能看到：

```
猜一个 1 到 100 的数字：50
偏小了，再试试～
猜一个 1 到 100 的数字：75
偏大了，再试试～
猜一个 1 到 100 的数字：62
猜对了！你一共用了 3 次。
偷偷告诉你，答案是 62。
```

**这个作品把三讲的内容串成了一条线：**

- `while True` 负责"一直猜"。
- `break` 负责"猜对就收工"。
- `tries` 负责数次数（第13讲的计数器）。
- `if / elif / else` 负责判断偏大、偏小、猜对（第12讲）。

**为什么这里不用 `for`？** 因为猜之前，谁也不知道要猜几次。`for` 需要提前写死次数，`while` 不需要。

**升级挑战：只给 7 次机会。** 把 `while True` 改成 `while tries < 7:`，循环结束后再判断一次 `guess == secret`，决定"赢"还是"次数用完"。注意：循环前要先写一句 `guess = 0`，否则第一次检查 `guess != secret` 时，`guess` 还不存在。

## 🎨 turtle 时间：会画圈的小龟

`while` 不只能猜数字，也能指挥海龟：

```python
import turtle

t = turtle.Turtle()
t.speed(0)

turns = 0

while turns < 12:
    t.circle(50)
    t.left(30)
    turns = turns + 1

turtle.done()
```

小龟会画 12 个圆，每个圆转 30 度，叠成一朵花。

- 把 `12` 改成 `6`，花会变稀。
- 把 `30` 改成 `15`，圆会叠得更密。
- 把 `turns` 忘了加 1，小龟就会永远画下去——又是一个死循环。

## 嵌套循环初步：九九乘法表

循环里还可以套循环。外面的循环管"行"，里面的循环管"列"：

```python
for row in range(1, 10):
    for col in range(1, row + 1):
        print(f"{col}×{row}={col*row}", end="  ")
    print()
```

输出开头几行：

```
1×1=1
1×2=2  2×2=4
1×3=3  2×3=6  3×3=9
...
```

三个关键点：

1. **外层** `row` 从 1 走到 9，代表第几行。
2. **内层** `col` 从 1 走到 `row`，所以第 1 行 1 个算式，第 2 行 2 个，第 3 行 3 个。
3. 最后的 `print()` 缩进在外层里、内层外：内层每跑完一行，它才换一次行。

`end="  "` 是 `print` 的一个小开关，意思是"打印完先别换行，后面跟两个空格"。**这是现成玩具，先照抄**；等以后调试程序时，我们会经常用到它。

**嵌套循环最多先玩两层。** 三层以上，人脑就开始打结了。

## ⚠️ 报错博物馆：本讲三个高频坑

**一、`while` 后面漏了冒号**

```python
count = 5
while count > 0
    print(count)
    count = count - 1
```

```
SyntaxError: expected ':'
```

和 `if`、`for` 一样，`while` 那一行的末尾必须有冒号。

**二、循环体没有缩进**

```python
count = 5
while count > 0:
print(count)
```

```
IndentationError: expected an indented block after 'while' statement on line 2
```

`while` 后面必须跟一块缩进的循环体。把 `print` 往右推 4 格。

**三、死循环（不报错，但永远不停）**

```python
n = 5

while n > 0:
    print(n)
```

屏幕上无限刷 `5`。这不是语法错误，程序"很听话"，只是永远等不到条件变 `False`。

**遇到死循环，先找"谁负责改变条件"。** 找到那一行，看看它是不是被漏了、被 `continue` 跳过了，或者根本没写。

## 🔍 发现了吗

1. `while` 每一轮开始前都检查条件，条件为 `True` 才执行循环体。
2. 循环体里必须有东西让条件最终变成 `False`，否则就是死循环。
3. `break` 结束整个循环；`continue` 只跳过本轮剩下的代码。
4. `break` / `continue` 管的是最近的一层循环，不是 `if`。
5. `while True` 不是坏东西，配上 `break` 就是游戏主循环的标准写法。
6. `for` 适合知道次数，`while` 适合只知道条件。

## ✏️ 闯关挑战

### ⭐ 基础

**第 1 题**　用 `while` 打印 5、4、3、2、1，最后打印"发射！"。

<details><summary>参考答案</summary>

```python
count = 5

while count > 0:
    print(count)
    count = count - 1

print("发射！")
```

检查点：`count = count - 1` 必须在循环体里，而且不能让 `print` 把它挤到外面。

</details>

**第 2 题**　用 `while` 求 1 到 100 的和。

<details><summary>参考答案</summary>

```python
n = 1
total = 0

while n <= 100:
    total = total + n
    n = n + 1

print(total)
```

输出 `5050`。`total` 是累加器（第13讲），`n` 是计数器；两个都要在循环体里更新。

</details>

### ⭐⭐ 提升

**第 3 题**　打印 1 到 10，但遇到 7 就立刻停止，后面的 8、9、10 都不打印。

<details><summary>参考答案</summary>

```python
for i in range(1, 11):
    if i == 7:
        break
    print(i)
```

`break` 一执行，整个循环立刻结束，所以只打印 1 到 6。

</details>

**第 4 题**　打印 1 到 10，但跳过 3 的倍数（3、6、9）。

<details><summary>参考答案</summary>

```python
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i)
```

`continue` 只跳过当前这一轮，所以 3、6、9 不打印，其他数字照常。

</details>

### ⭐⭐⭐ 挑战

**第 5 题**　不断输入分数，输入 `-1` 时结束，最后打印总分和平均分。

<details><summary>参考答案</summary>

```python
total = 0
count = 0

while True:
    score = int(input("请输入分数（输入 -1 结束）："))

    if score == -1:
        break

    total = total + score
    count = count + 1

print("总分：", total)
print("平均分：", total / count)
```

`-1` 是哨兵值，不是分数。注意：这个版本假设你至少输入了一个分数，否则 `count` 是 0，最后求平均分会触发 `ZeroDivisionError`。可以自己加一个 `if count > 0:` 保护。

</details>

**第 6 题**　用嵌套循环打印九九乘法表。

<details><summary>参考答案</summary>

```python
for row in range(1, 10):
    for col in range(1, row + 1):
        print(f"{col}×{row}={col*row}", end="  ")
    print()
```

外层 `row` 管行，内层 `col` 管列；`print()` 在外层里、内层外，负责每行结束后换行。

</details>

## 🏆 今日徽章：**循环掌控徽章**

拿到它意味着：你不再只会"数着次数重复"，而是能"盯着条件重复"，还能在关键时刻踩刹车、跳站。

`for` 和 `while` 是循环的两条腿。知道什么时候用哪条，你就能让程序替你干那些又长又烦的活儿。

## 下集预告

现在你的程序会判断、会循环，已经能干不少事了。但你可能已经发现一个问题：**同样的几行代码，总是在不同地方重复写。**

比如"检查密码"这一段，登录要用、改密码要用、退出前还要用。复制粘贴三遍，改一处就得改三处，迟早漏掉。

第15讲：**函数基础**。把一段常用的代码录成一张"技能卡"，起个名字，以后随叫随到。

第16讲：**函数进阶**。全局变量、递归，看看函数怎么改外面的变量，又怎么自己叫自己。
