# 附录 B 常见报错门诊表

> **怎么用这张表**
> 1. 先看报错**最后一行**，找到病名。
> 2. 再到表里查"人话翻译"和"药方"。
> 3. 一次只改一个地方，改完立刻运行。
> 4. 红色报错不是骂你，它是在告诉你"病灶在哪"。

## 先看懂一张报错单

```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(10 / number)
          ~~~^~~~~~~~
ZeroDivisionError: division by zero
```

| 位置 | 作用 | 这一行告诉你 |
| --- | --- | --- |
| 最后一行 | 病名 | `ZeroDivisionError`：除以 0 了 |
| `line 3` | 病房 | 第 3 行出事 |
| `^` 箭头 | 病灶 | 具体是 `10 / number` 这里 |
| 上面几行 | 病历 | 程序一路调用到这里的过程 |

**急救三步：读最后一行 → 找 `line N` → 打印现场变量。**

如果一次冒出好几个错误，**先修第一个**。第一个修好，后面的可能自动消失。

## 一、语法与缩进

| 报错原文 | 人话翻译 | 常见现场 | 药方 |
| --- | --- | --- | --- |
| `SyntaxError: expected ':'` | 这里应该有个冒号 | `if x > 0` 后面忘写 `:` | 在 `if`、`for`、`while`、`def`、`class` 行尾补 `:` |
| `IndentationError: expected an indented block after 'if' statement on line 1` | `if` 里面没有缩进 | `if` 的下一行顶格写 | 下一行缩进 4 个空格 |
| `IndentationError: unexpected indent` | 这里不该缩进 | 复制代码多带了空格 | 删掉多余空格，和上一行对齐 |
| `TabError: inconsistent use of tabs and spaces in indentation` | 缩进里混用了 Tab 和空格 | 复制来的代码用 Tab，自己手敲的是空格 | 全部改成 4 个空格，编辑器里开启"Tab 转空格" |
| `SyntaxError: '(' was never closed` | 左括号没关上 | `print((1 + 2)` | 补上右括号 |
| `SyntaxError: invalid character '“' (U+201C)` | 用了中文引号 | `print(“你好”)` | 切成英文引号 `" "` |
| `SyntaxError: closing parenthesis ')' does not match opening parenthesis '['` | 括号种类配错 | `print([1, 2)` | `[` 配 `]`，`(` 配 `)` |

## 二、名字与类型

| 报错原文 | 人话翻译 | 常见现场 | 药方 |
| --- | --- | --- | --- |
| `NameError: name 'pritn' is not defined` | 不认识这个名字 | `pritn("hi")` | 检查拼写，改成 `print` |
| `NameError: name 'score' is not defined` | 变量还没定义 | 先 `print(score)`，后赋值 | 先写 `score = 0`，再使用 |
| `TypeError: can only concatenate str (not "int") to str` | 字符串只能和字符串粘 | `"5" + 3` | `"5" + str(3)`，或 `int("5") + 3` |
| `TypeError: unsupported operand type(s) for +: 'int' and 'str'` | 数字和字符串不能加 | `3 + "5"` | 先转换类型，再计算 |
| `ValueError: invalid literal for int() with base 10: 'abc'` | `int()` 收到字母 | `int("abc")` | 输入数字，或用 `try / except` 兜住 |
| `TypeError: 'float' object cannot be interpreted as an integer` | `range` 只收整数 | `range(2.5)` | `range(int(2.5))` |
| `TypeError: 'int' object is not iterable` | 整数不能一个个遍历 | `for i in 5:` | `for i in range(5):` |

## 三、值、下标、键

| 报错原文 | 人话翻译 | 常见现场 | 药方 |
| --- | --- | --- | --- |
| `ZeroDivisionError: division by zero` | 不能除以 0 | `10 / 0` | 先判断除数是不是 0 |
| `ZeroDivisionError: integer division or modulo by zero` | `//` 不能除以 0 | `10 // 0` | 先判断除数 |
| `ZeroDivisionError: integer modulo by zero` | `%` 不能除以 0 | `10 % 0` | 先判断除数 |
| `IndexError: list index out of range` | 下标超出范围 | `[1, 2, 3][5]` | 检查 `len()` 和下标 |
| `KeyError: '小强'` | 字典里没有这个键 | `d["小强"]` | 用 `in` 判断，或用 `get()` |
| `TypeError: 'set' object is not subscriptable` | 集合不能按下标取 | `s[0]` | 用 `for x in s`，或先转成列表 |
| `TypeError: 'tuple' object does not support item assignment` | 元组不能改 | `t[0] = 9` | 要改就用列表 |
| `TypeError: unhashable type: 'list'` | 列表不能当字典的键 | `{[]: 1}` | 键换成字符串、数字或元组 |

## 四、函数、类、异常

| 报错原文 | 人话翻译 | 常见现场 | 药方 |
| --- | --- | --- | --- |
| `TypeError: Apple.__init__() missing 3 required positional arguments: 'x', 'y', and 'speed'` | 创建对象少给材料 | `Apple()` | 按 `__init__` 的参数补齐 |
| `AttributeError: 'dict' object has no attribute 'x'` | 字典不能用点取键 | `d.x` | 用 `d["x"]` |
| `UnboundLocalError: cannot access local variable 'x' where it is not associated with a value` | 函数里把全局变量当成了局部变量 | 函数内先 `print(x)`，后 `x = 2` | 加 `global x`，或把 `x` 当参数传 |
| `RecursionError: maximum recursion depth exceeded` | 递归没有出口 | 忘了写终止条件 | 先写 base case，再写"小一号的自己" |
| `NameError: name 'ValueErrror' is not defined. Did you mean: 'ValueError'?` | `except` 的错误名拼错 | `except ValueErrror:` | 改成 `ValueError` |
| `TypeError: 'NoneType' object is not subscriptable` | 拿到的是 `None` | `a = lst.sort()` 后 `a[0]` | `sort()` 原地排序，先排序再取 |

## 五、文件、模块、图形

| 报错原文 | 人话翻译 | 常见现场 | 药方 |
| --- | --- | --- | --- |
| `FileNotFoundError: No file '小球.png' found in working directory '...'` | 文件没找到（pygame 版报错） | 图片路径写错，或不在运行目录 | 检查文件名、路径和运行目录 |
| `ModuleNotFoundError: No module named 'pygame'` | 没装 pygame | 新电脑直接 `import pygame` | 运行 `pip install pygame` |
| `ModuleNotFoundError: No module named 'tkinter'` | 没装 tkinter | `turtle` 启动失败 | 重装 Python 时勾选 tcl/tk |
| `AttributeError: 'pygame.rect.Rect' object has no attribute 'collide_rect'` | 方法名拼错 | `rect.collide_rect(other)` | 改成 `colliderect` |
| `TypeError: Invalid rect, all 4 fields must be numeric` | 传进去的不是矩形 | `colliderect(apple.rect)` 忘了括号 | 写 `apple.rect()` |
| `TypeError: center argument must be a pair of numbers` | 圆心要两个数 | 圆心写成 `(x, y, 20)` | 圆心写 `(x, y)`，半径单独传 |
| `ValueError: invalid color argument` | 颜色格式不对 | RGB 写成 `(300, 0, 0)` | 红绿蓝每个数都在 0—255 |

## 六、不报错但不对

有些问题不会出现红字，但游戏就是不对劲。这些也要会查。

| 现象 | 可能原因 | 药方 |
| --- | --- | --- |
| 程序没反应 | 主循环没写，或没处理事件 | 检查 `while running:` 和 `pygame.event.get()` |
| 窗口一闪就关 | 缺 `pygame.display.flip()`，或没处理 QUIT | 每帧 `flip()`，事件里处理 `QUIT` |
| 物体不动 | 只画了，没更新坐标；或先画后更新 | 先更新坐标，再画 |
| 分数不加 | 没检测到碰撞，或变量没更新 | 打印两个 `Rect`，检查 `colliderect()` |
| 游戏结束后还在动 | 没加状态开关 | 用 `if not game_over:` 包住更新逻辑 |
| 改了列表，另一个也变 | 两个名字指向同一个列表（别名） | 用 `b = a[:]` 复制 |
| 元组或字符串改不了 | 它们不可变 | 造一个新对象，不要原地改 |
| 金苹果只加 1 分 | 加分写死 1，没用 `apple.value` | 用 `apple.value` 加分 |

## 报错类型速记

| 类型 | 一句话 |
| --- | --- |
| `SyntaxError` | 语法写错了，Python 读不懂 |
| `IndentationError` | 缩进没排好队 |
| `TabError` | 缩进里混用了 Tab 和空格 |
| `NameError` | 名字不认识 |
| `TypeError` | 类型不匹配 |
| `ValueError` | 类型对，但值不对 |
| `IndexError` | 下标越界 |
| `KeyError` | 字典里没这个键 |
| `AttributeError` | 对象没有这个属性或方法 |
| `ZeroDivisionError` | 除以 0 |
| `FileNotFoundError` | 文件找不到 |
| `ModuleNotFoundError` | 模块没安装 |
| `UnboundLocalError` | 局部变量还没赋值就用了 |
| `RecursionError` | 递归太深，没有出口 |
