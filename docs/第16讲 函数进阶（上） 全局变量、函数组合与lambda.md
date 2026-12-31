# 第16讲 函数进阶（上） 全局变量、函数组合与lambda

> **本篇目标**
> 学完这一讲，你能做到三件事：
> 1. 我能分清局部变量和全局变量，知道 `global` 什么时候必须写、为什么平时要少用。
> 2. 我能用参数和返回值传递数据，还能把一个函数当作积木，放进另一个函数。
> 3. 我能用 `lambda` 写一行就能说清的小函数，也知道复杂逻辑仍然应该交给 `def`。

<!-- -->

> **预计用时**：阅读 25 分钟 / 含练习 60 分钟　|　**准备**：第15讲的 `def`、参数、`return`、局部变量
>
> **配套文件**：`code/第16讲_全局变量与lambda.py`

## 从一个问题开始

第15讲的函数像一台榨汁机：塞进参数，吐出返回值。你用得很顺手，但机器外面还有两个问题：

- 函数里的变量，和函数外的变量，是同一个吗？
- 一个函数做好一件小事后，另一个函数能不能直接使用它的本领？

第一个问题叫**作用域**，第二个问题要靠**函数组合**。最后，我们还会认识一张写小函数的"便利贴"——`lambda`。

## 秘密一：变量住在哪里

先看一段熟悉的代码：

```python
def demo():
    x = 10
    print("函数里：", x)

demo()
print("函数外：", x)
```

输出：

```
函数里： 10
NameError: name 'x' is not defined
```

`x` 是**局部变量**，只住在函数内部。函数一结束，它的房间就关门了，外面找不到它。

### 全局变量：放在客厅的大白板

如果变量写在所有函数外面呢？

```python
score = 0

def show_score():
    print("当前分数：", score)

show_score()
```

输出：

```
当前分数： 0
```

`score` 写在函数外面，叫**全局变量**。函数里可以**读**它，不需要任何声明。

你可以把全局变量想成客厅里的一块大白板：

- **全局变量**：客厅白板，谁都能看。
- **局部变量**：自己桌上的草稿纸，出门就丢。

### 想改全局变量，必须写 `global`

读可以，改不行。看：

```python
score = 0

def add_score(points):
    score = score + points

add_score(10)
```

运行会报错：

```
UnboundLocalError: cannot access local variable 'score' where it is not associated with a value
```

为什么？因为函数里只要出现 `score = ...` 这种**赋值**，Python 就认为你想造一个局部变量 `score`；可右边又要读 `score`，它还没值，于是报错了。

正确写法是先用 `global` 声明：

```python
score = 0

def add_score(points):
    global score
    score = score + points

add_score(10)
add_score(5)
print(score)
```

输出：

```
15
```

`global score` 的意思是："下面这个 `score`，说的是客厅白板上那个，不是我桌上的草稿纸。"

**注意：`global` 是声明，不是读取许可。** 它的意思是："下面这个名字，用的是外面客厅白板上的那个。" 哪怕外面还没有这个变量，函数里用 `global` 声明后再赋值，也会在外面新建出来；不过**推荐先在外面定义好**，这样谁读代码都能一眼看到这块白板。

### 同名的两块"记分牌"

不写 `global` 时，函数里的赋值会造出一块新的局部记分牌：

```python
score = 100

def change_score():
    score = 20
    print("函数里：", score)

change_score()
print("函数外：", score)
```

输出：

```
函数里： 20
函数外： 100
```

两个 `score` 名字相同，却住在不同房间。函数里的局部变量被改成 20，函数外的全局变量仍然是 100。

### 但别把 `global` 当万能胶

`global` 很方便，也很危险：任何函数都能改白板，程序一大，你根本不知道是谁改的。

**能用参数和返回值解决的，就别用 `global`。**

```python
score = 0

def add_score(score, points):
    return score + points

score = add_score(score, 10)
score = add_score(score, 5)
print(score)
```

输出还是 `15`，但数据怎么进来、怎么出去，一目了然：

1. 原来的 `score` 从参数入口进去。
2. 函数算出新分数，用 `return` 交回来。
3. 外面的 `score = ...` 接住并保存新分数。

> **口诀：能传参就传参，能返回就返回；`global` 只留给真正全场共享的东西，比如游戏总分、设置开关。**

## 秘密二：函数可以调用函数

第15讲的 `grade` 榨汁机，今天可以直接拿来当积木：

```python
def grade(score):
    if score >= 90:
        return "优秀"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"

def report(name, score):
    return f"{name}：{grade(score)}"

print(report("小明", 95))
print(report("小红", 72))
```

输出：

```
小明：优秀
小红：及格
```

`report` 里面调用了 `grade`。`grade(score)` 先返回等级文字，`report` 再把名字和等级拼起来。

函数不是孤岛，它们可以像积木一样搭起来：

> **小函数负责一件小事，大函数负责把小事拼起来。**

还可以让同一个函数连续工作两次：

```python
def double(n):
    return n * 2

def quadruple(n):
    return double(double(n))

print(quadruple(5))
```

输出：

```
20
```

计算 `double(double(5))` 时，Python 先算里面的 `double(5)`，得到 10；再算外面的 `double(10)`，得到 20。这就是**函数组合**：一个函数的结果，成为另一个函数的参数。

注意：这里的 `score`、`n` 都是各自函数的局部变量。即使不同函数使用同一个参数名，它们也住在不同房间，互不影响。

## 秘密三：`lambda` 是一行函数便利贴

有些函数特别小，只有一道计算。例如"把一个数变成两倍"，用 `def` 是这样：

```python
def double_def(n):
    return n * 2
```

用 `lambda`，可以把同样的小函数写成一行：

```python
double = lambda n: n * 2

print(double_def(4))
print(double(4))
```

输出：

```
8
8
```

它的格式是：

```python
lambda 参数: 表达式
```

- `lambda` 表示"我要造一个小函数"。
- 冒号前写参数，就像 `def` 的括号里写参数。
- 冒号后写一个表达式，计算结果会自动返回，**不用也不能写 `return`**。
- `double = ...` 给这个小函数贴上名字，之后仍然用 `double(4)` 调用。

两个参数也可以：

```python
add = lambda a, b: a + b

print(add(2, 3))
```

输出：

```
5
```

它和下面的 `def` 做的是同一件事：

```python
def add(a, b):
    return a + b
```

`lambda` 适合一行就能说清的简单计算。需要 `if / elif / else`、循环、多个步骤，或者逻辑读起来不直观时，仍然使用 `def`。清楚，比短更重要。

> **`def` 是一台完整的榨汁机，`lambda` 是只榨一小杯的随身杯。**

## ⚠️ 报错博物馆：本讲两个高频坑

**一、想改全局变量，却忘了 `global`**

```python
score = 0

def add_score(points):
    score = score + points

add_score(10)
```

```
UnboundLocalError: cannot access local variable 'score' where it is not associated with a value
```

Python 把函数里的 `score = ...` 当成了局部变量，可右边又要读它，于是"还没赋值就拿来用"。

改正：在函数第一行写 `global score`，或者更好——用参数和返回值，不碰全局变量。

**二、在 `lambda` 里写了 `return`**

```python
double = lambda n: return n * 2
```

```
SyntaxError: invalid syntax
```

`lambda` 的冒号后面只能放一个表达式，结果会自动返回。把 `return` 删掉：

```python
double = lambda n: n * 2
```

如果这道计算已经不是一句话能看清的，就换回熟悉的 `def`。

## 🔍 发现了吗

1. 局部变量只活在函数里，全局变量写在所有函数外面。
2. 函数里**读**全局变量不用声明，**改**全局变量才要 `global`。
3. 不写 `global` 就在函数里赋值，通常会创建同名的局部变量，不会改到外面的全局变量。
4. `global` 很方便，但会让人搞不清谁改了数据；能传参、能返回，就别用它。
5. 函数可以调用函数，一个函数的返回值还能成为另一个函数的参数。
6. `lambda 参数: 表达式` 能写简单的一行函数；复杂逻辑仍然交给 `def`。

## ✏️ 闯关挑战

### ⭐ 基础

**第 1 题**　用全局变量做一个计分器：初始 `score = 0`，写 `add_score(points)`，每次把分数加上去；调用两次（加 10、加 5），打印总分。

**第 2 题**　写两个函数：`double(n)` 返回 `n` 的两倍，`quadruple(n)` 返回 `n` 的四倍。要求 `quadruple` 调用 `double`，不要自己写乘法。

### ⭐⭐ 提升

**第 3 题**　不运行，先写出两行输出，并指出两个 `x` 分别是局部变量还是全局变量：

```python
x = 10

def change():
    x = 20
    print("函数里：", x)

change()
print("函数外：", x)
```

**第 4 题**　不用 `global`，用参数和返回值重写第 1 题。仍然加 10、加 5，并打印最后的总分。

### ⭐⭐⭐ 挑战

**第 5 题**　用 `lambda` 写一个名为 `double` 的小函数，让 `double(6)` 返回 `12`；再用 `def` 写一个同样功能的 `double_def(n)`，比较两种写法。

**第 6 题**　用 `lambda` 写一个名为 `add` 的小函数，接收 `a`、`b` 两个参数并返回它们的和。打印 `add(2, 3)` 和 `add(10, 20)` 的结果。

## 🏆 今日徽章：**白板徽章**

拿到它意味着：你知道变量住在哪里，不会把客厅白板和桌上草稿纸混成一团；你也会用参数、返回值和函数组合，让数据走一条清楚的路。

`lambda` 则让你的工具箱多了一张便利贴。简单计算可以写得短，复杂事情仍然慢慢写清楚。

## 下集预告

今天，函数可以调用别的函数。可如果一台榨汁机的流程里，下一步恰好是"再开一次这台榨汁机"呢？

它要怎样让问题一次次变小？又要在哪里踩刹车，才不会永远叫自己？

第17讲：**函数进阶（下）**。递归与会自己叫自己的函数。
