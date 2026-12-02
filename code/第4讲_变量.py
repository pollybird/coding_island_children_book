# 第4讲 变量 —— 配套可运行代码
# 本文件从第一行到最后一行都能跑完，故意写错的例子都用 try 接住了。
#
# 一个重要说明：正文里报错会显示
#   NameError: name 'habby' is not defined. Did you mean: 'hobby'?
#   那句 Did you mean 提醒，那是因为你直接运行、程序崩掉时，
#   Python 才会在最后的 traceback 里附上 "Did you mean" 这句提醒。
# 本文件用 try 把报错接住了，所以下面打印出来的 e 里**没有**那句提醒，这是正常的。
# 想看到那句提醒，请单独把这三行抄到一个新文件里直接运行：
#   hobby = "骑车"
#   print(habby)

print("=== 盒子可以换东西 ===")
name = "小明"
print(name)
name = "小红"
print(name)

print("=== 左手接球：左边必须是盒子 ===")
my_name = "小码"
print(my_name)

print("=== 记分牌三帧 ===")
score = 0
print(score)
score = score + 1
print(score)
score = score + 1
print(score)

print("=== 偷懒写法 += ===")
total = 0
total += 2
total += 2
print(total)

print("=== 双人记分牌（全世界游戏的计分原型）===")
ming = 0
hong = 0
ming = ming + 1
ming = ming + 1
ming = ming + 1
hong = hong + 1
hong = hong + 1
hong = hong + 1
hong = hong + 1
hong = hong + 1
print(f"小明 {ming} 分，小红 {hong} 分，一共 {ming + hong} 分")

print("=== 两杯水互换：找个空杯子当中间人 ===")
a = "柠檬水"
b = "苏打水"
c = a
a = b
b = c
print(a)
print(b)

print("=== 一行魔法 ===")
x, y = "左", "右"
x, y = y, x
print(x, y)

print("=== 物品档案卡 ===")
pet_name = "豆豆"
pet_age = 3
pet_food = "小鱼干"
print(f"我的宠物叫{pet_name}，今年{pet_age}岁，最爱吃{pet_food}。")

print("=== 记住这个实验，第13讲它会回来 ===")
a = 5
b = a
a = 100
print(a)
print(b)

print("=== 一分钟跳绳计数器 ===")
count = 0
count = count + 1
print(f"第 {count} 个")
count = count + 1
print(f"第 {count} 个")
count = count + 1
print(f"第 {count} 个")
count = count + 1
print(f"第 {count} 个")
count = count + 1
print(f"第 {count} 个")
print(f"总共 {count} 个")

print("=== 第 6 题 甲段 ===")
price = 5
price = price + 3
print(price)

print("=== 报错演示区（都被 try 接住，所以程序不会中断）===")
# 注意每个 exec 后面都带一个空的 {}，意思是"在一个独立的小房间里试错"，
# 否则 "print = 3" 会把真正的 print 抢走，整个文件后面都没法打印了。
try:
    hobby = "骑车"
    print(habby)
except NameError as e:
    print("坑一 NameError →", e)

try:
    print(total_undefined)
except NameError as e:
    print("坑二 NameError →", e)

try:
    exec("print = 3\nprint('你好')", {})
except TypeError as e:
    print("坑三 TypeError →", e)

try:
    exec("score9 = score9 + 1", {})
except NameError as e:
    print("坑四 NameError →", e)

try:
    exec("2score = 10", {})
except SyntaxError as e:
    print("规矩一 SyntaxError →", e.msg)

try:
    exec("my score = 10", {})
except SyntaxError as e:
    print("规矩二 SyntaxError →", e.msg)

try:
    exec("class = 3", {})
except SyntaxError as e:
    print("规矩三 SyntaxError →", e.msg)

print("=== 全部演示完成，说明上面每个报错都被稳稳接住了 ===")
