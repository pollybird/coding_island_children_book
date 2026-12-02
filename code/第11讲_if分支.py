# 第11讲 分支结构（上）—— if 如果……就……
print("=== 1. 及格判定 ===")
score = 85
if score >= 60:
    print("及格了")
print("检查结束")

print("=== 2. 密码检查 ===")
password = "python123"
if password == "python123":
    print("密码正确，欢迎进入")

print("=== 3. 过山车检票机 ===")
height = 145
age = 11
if height >= 140 and age >= 10:
    print("欢迎乘坐过山车！")
    print("请系好安全带。")
print("检票结束")

print("=== 4. 缩进决定归属 ===")
score = 59
if score >= 60:
    print("这句在 if 里面，不会打印")
print("这句在 if 外面，一定打印")

print("=== 第1题 及格判定（模拟输入） ===")
score = 72
if score >= 60:
    print("及格")

print("=== 第2题 密码检查 ===")
password = "python123"
if password == "python123":
    print("欢迎进入")

print("=== 第3题 过山车升级 ===")
height = 150
age = 9
if height >= 140 and age >= 10:
    print("可以乘坐")
print("检票结束")

print("=== 第5题 门票检查（or） ===")
height = 120
with_parent = True
if height >= 140 or with_parent:
    print("可以进入")

print("=== 第6题 读程序 ===")
age = 12
if age >= 10:
    print("A")
    print("B")
print("C")
