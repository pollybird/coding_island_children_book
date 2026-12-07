# 附录 A 术语小词典

> **怎么用这本小词典**
> 1. 按类别找，不用从头背。
> 2. 先看"孩子话"，再看"小例子"。
> 3. 图标只是提示，不是考试内容。
> 4. 写代码卡住时，回来查一个词，比重新翻一整讲快。

## 一、入门与运行

| 图标 | 中文 | English | 孩子话 | 小例子 |
| --- | --- | --- | --- | --- |
| ⌘ | 编程 | programming | 给计算机写一步一步的指令 | 写一个问候程序 |
| ▤ | 程序 | program | 一组按顺序执行的指令 | `print("你好")` |
| → | 指令 | instruction | 让计算机做一件事的一条命令 | `print("Hi")` |
| ☰ | 算法 | algorithm | 解决问题的步骤 | 先输入，再计算，再输出 |
| Py | Python | Python | 一种像英语一样好读的语言 | `print("Hello")` |
| ⇄ | 解释器 | interpreter | 逐行把 Python 翻译给计算机 | 点运行后，解释器开始工作 |
| ▣ | 编辑器 | editor | 写代码的软件 | Thonny、VS Code |
| ▶ | 运行 | run | 让程序开始执行 | 按运行按钮 |

## 二、变量与类型

| 图标 | 中文 | English | 孩子话 | 小例子 |
| --- | --- | --- | --- | --- |
| □ | 变量 | variable | 贴了名字的盒子 | `score = 10` |
| ← | 赋值 | assignment | 把右边放进左边的盒子 | `age = 9` |
| T | 数据类型 | data type | 盒子里装的是哪一类东西 | `type(3)` 得 `int` |
| # | 整数 | integer / int | 没有小数点的数 | `3`、`-7` |
| 0.5 | 小数 | float | 带小数点的数 | `3.14` |
| " " | 字符串 | string / str | 一串字符，必须带引号 | `"小码"` |
| ◐ | 布尔 | boolean / bool | 只有真和假两个答案 | `True`、`False` |
| ⇄ | 类型转换 | type conversion | 把一种类型换成另一种 | `int("5")` |
| ∅ | None | None | 表示"什么都没有"的空值 | `x = None` |

## 三、运算与逻辑

| 图标 | 中文 | English | 孩子话 | 小例子 |
| --- | --- | --- | --- | --- |
| + | 算术运算符 | arithmetic operator | 加减乘除等计算符号 | `3 + 2` |
| // | 整除 | floor division | 只留整份，不要余数 | `7 // 2` 得 `3` |
| % | 取余 | modulo | 分完后剩下多少 | `7 % 2` 得 `1` |
| ** | 幂 | power | 一个数自己乘自己几次 | `2 ** 3` 得 `8` |
| <> | 比较运算符 | comparison operator | 比大小，结果只有真假 | `5 > 3` 得 `True` |
| & | 逻辑运算符 | logical operator | 把几个条件连起来 | `age >= 8 and age <= 12` |
| ( ) | 优先级 | precedence | 先算谁、后算谁 | `(3 + 2) * 4` |

## 四、流程控制

| 图标 | 中文 | English | 孩子话 | 小例子 |
| --- | --- | --- | --- | --- |
| ↓ | 顺序结构 | sequence | 从上往下一行一行执行 | 先输入，再计算 |
| Y | 分支 | branch | 条件成立走一条路，不成立走另一条 | `if score >= 60:` |
| ? | 条件 | condition | 一个能回答真或假的判断 | `score >= 60` |
| ⇥ | 缩进 | indentation | 用空格表示"属于里面" | `if` 里面的代码要缩进 |
| ↻ | 循环 | loop | 让一段代码重复执行 | `for i in range(3):` |
| ↦ | 遍历 | iterate | 把一串东西一个一个取出来 | `for x in [1, 2, 3]:` |
| n | range | range | 生成一串整数 | `range(1, 5)` 得 1、2、3、4 |
| Σ | 累加器 | accumulator | 一边循环一边把数加起来 | `total = total + x` |
| ■ | break | break | 立刻跳出整个循环 | `if x == 0: break` |
| ↷ | continue | continue | 跳过这一轮，直接下一轮 | `if x < 0: continue` |
| ◎ | 嵌套循环 | nested loop | 循环里面还有循环 | 九九乘法表 |

## 五、函数

| 图标 | 中文 | English | 孩子话 | 小例子 |
| --- | --- | --- | --- | --- |
| ƒ | 函数 | function | 把一段代码做成榨汁机 | `def greet():` |
| def | 定义 | define | 造一台榨汁机 | `def add(a, b):` |
| ( ) | 调用 | call | 开动这台榨汁机 | `add(2, 3)` |
| (x) | 参数 | parameter | 榨汁机收进来的材料 | `def add(a, b)` 里的 a、b |
| =x | 默认参数 | default argument | 参数没传时用的备用值 | `def greet(name="朋友"):` |
| ← | 返回值 | return value | 榨汁机交回来的结果 | `return a + b` |
| { } | 局部变量 | local variable | 只在函数内部活着的小盒子 | 函数里的 `temp` |
| ↑ | 全局变量 | global variable | 函数外面的大盒子 | 模块顶部的 `score` |
| ↻ | 递归 | recursion | 函数自己调用自己 | 阶乘、倒计时 |

## 六、容器：列表、元组、字典、集合

| 图标 | 中文 | English | 孩子话 | 小例子 |
| --- | --- | --- | --- | --- |
| [ ] | 列表 | list | 一排有编号的格子 | `[1, 2, 3]` |
| 0 | 元素 | element | 列表里的一个东西 | `[1, 2, 3]` 里的 2 |
| len | 长度 | length | 数一数容器里有多少个 | `len([1, 2, 3])` 得 `3` |
| # | 下标 | index | 元素的位置编号，从 0 开始 | `a[0]` |
| [a:b] | 切片 | slice | 一次取走一段 | `a[1:4]` |
| + | 列表方法 | list method | 列表会做的动作 | `append`、`sort` |
| [[]] | 嵌套列表 | nested list | 列表里面还有列表 | `[[1, 2], [3, 4]]` |
| = | 别名 | alias | 两个名字指向同一个东西 | `b = a` |
| [:] | 浅拷贝 | shallow copy | 复制外层，里面还共用 | `b = a[:]` |
| ( ) | 元组 | tuple | 不能改的一排格子 | `(3, 5)` |
| ▣ | 不可变 | immutable | 内容定下来就不能换 | 改元组会报 `TypeError` |
| a,b | 解包 | unpacking | 把一格一格分给变量 | `x, y = (3, 5)` |
| { } | 字典 | dictionary / dict | 按名字找东西的抽屉柜 | `{"name": "小码"}` |
| k:v | 键值对 | key-value pair | 名字和内容配成一对 | `"age": 9` |
| g | get | get | 找不到键也不炸，可给默认值 | `d.get("age", 0)` |
| {•} | 集合 | set | 不重复、没顺序的袋子 | `{1, 2, 3}` |
| 1 | 去重 | deduplicate | 重复的东西只留一个 | `set([1, 1, 2])` 得 `{1, 2}` |
| ∩ | 集合运算 | set operation | 交集、并集、差集 | `a & b`、`a.union(b)` |

## 七、字符串

| 图标 | 中文 | English | 孩子话 | 小例子 |
| --- | --- | --- | --- | --- |
| " " | 字符串方法 | string method | 字符串会做的动作 | `upper()`、`strip()` |
| split | 拆分 | split | 按分隔符把一句话拆成列表 | `"a,b".split(",")` |
| join | 合并 | join | 把列表拼成一句话 | `",".join(["a", "b"])` |
| f"" | f-string | f-string | 在字符串里挖空填变量 | `f"得分：{score}"` |
| \n | 转义字符 | escape character | 用反斜杠表示特殊字符 | `"a\nb"` |

## 八、图形与游戏

| 图标 | 中文 | English | 孩子话 | 小例子 |
| --- | --- | --- | --- | --- |
| t | 海龟绘图 | turtle | 会画画的海龟 | `turtle.forward(100)` |
| (x,y) | 坐标（turtle） | coordinate | 用两个数确定位置 | `(0, 0)` 是画布中心，y 向上 |
| (x,y) | 坐标（pygame） | coordinate | 用两个数确定位置 | `(0, 0)` 是窗口左上角，y 向下 |
| px | 像素 | pixel | 屏幕上的一个小点 | 窗口 800×600 |
| RGB | 颜色 | RGB color | 用红绿蓝三个数配颜色 | `(255, 0, 0)` 是红色 |
| py | pygame | pygame | 做游戏的 Python 库 | `pygame.init()` |
| S | Surface | Surface | 一张可以画的纸 | `screen` 也是一张 Surface |
| R | Rect | Rect | 一个有位置和大小的矩形 | `pygame.Rect(10, 20, 30, 40)` |
| ! | 事件 | event | 用户做了一件事的通知 | 按键、关窗口 |
| ↻ | 主循环 | main loop | 游戏一直转的大循环 | `while running:` |
| fps | 帧 / FPS | frame / FPS | 一秒钟翻多少页 | `clock.tick(60)` |
| ∩ | 碰撞 | collision | 两个矩形有没有重叠 | `rect1.colliderect(rect2)` |
| blit | 贴图 | blit | 把一张图贴到另一张图上 | `screen.blit(player, (x, y))` |
| F | 字体 | font | 用来在窗口里写字 | `font.render("得分", True, color)` |

## 九、类与对象

| 图标 | 中文 | English | 孩子话 | 小例子 |
| --- | --- | --- | --- | --- |
| C | 类 | class | 造对象的模具 | `class Apple:` |
| ● | 对象 | object | 用模具造出来的真实东西 | `apple = Apple(...)` |
| • | 属性 | attribute | 对象自己的数据 | `self.x` |
| ƒ | 方法 | method | 对象会做的动作 | `apple.move()` |
| init | `__init__` | initializer | 对象的出厂设置 | `def __init__(self, x):` |
| self | self | self | 当前这个对象自己 | `self.x = x` |
| ↑ | 继承 | inheritance | 从父类那里得到属性和方法 | `class GoldenApple(Apple):` |
| is-a | is-a | is-a | 子类"是一种"父类 | 金苹果 is-a 苹果 |
| 父/子 | 父类 / 子类 | parent / child class | 被继承的类 / 继承出来的类 | `Apple` / `GoldenApple` |
| override | 覆盖 | override | 子类重新定义父类的方法 | 重写 `draw` |
| ♻ | 重构 | refactor | 功能不变，把代码整理得更好读 | 用类重写《接苹果》 |
| super | super | super | 请父类先做出厂设置 | `super().__init__(x, y)` |

## 十、异常与调试

| 图标 | 中文 | English | 孩子话 | 小例子 |
| --- | --- | --- | --- | --- |
| ! | 异常 | exception | 程序运行中出的错 | `ValueError` |
| try | 试着做 / 接住 | try / except | 试着做，出错就接住 | `try: ... except: ...` |
| finally | 收尾 | else / finally | 没出错走 else，最后走 finally | `finally: print("结束")` |
| raise | 主动报警 | raise | 自己造一个错误 | `raise ValueError("不对")` |
| traceback | 报错信息 | traceback | 程序崩溃时打印的一串红字 | 最后一行最有用 |
| ⌕ | 调试 | debug | 找错、改错的过程 | 打印变量、单步运行 |
| bug | Bug | bug | 程序里的错误 | 修好一个 bug |
| ✓ | 自测 | self-test | 自己按清单测试 | 测接住、漏掉、重开 |

## 十一、项目

| 图标 | 中文 | English | 孩子话 | 小例子 |
| --- | --- | --- | --- | --- |
| ? | 需求 | requirement | 程序必须做到的事 | 篮子能移动 |
| ★ | 核心玩法 | core loop | 玩家反复做的那件事 | 接苹果 |
| state | 状态 | state | 游戏现在怎么样 | 分数、生命、关卡 |
| if | 规则 | rule | 什么时候发生什么 | 漏掉扣一条命 |
| ✎ | 草图 | sketch | 画在纸上的界面布局 | 左上角放分数 |
| ✓ | 自测清单 | checklist | 交房前逐项检查 | 能不能重开 |
| ▶ | 展示 | demo | 把作品讲给别人听 | 30 秒介绍 |

## 五对最容易混淆的词

| 词对 | 一句话区分 |
| --- | --- |
| 参数 vs 返回值 | 参数是进去的材料，返回值是出来的结果 |
| 列表 vs 元组 | 列表能改，元组不能改 |
| 类 vs 对象 | 类是模具，对象是压出来的饼干 |
| 属性 vs 方法 | 属性是"有什么"，方法是"会做什么" |
| `=` vs `==` | `=` 是放进盒子，`==` 是比一比 |
