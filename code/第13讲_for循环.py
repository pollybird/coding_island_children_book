print("--- range 三种写法 ---")
for i in range(5):
    print(i, end=" ")
print()
for i in range(1, 6):
    print(i, end=" ")
print()
for i in range(1, 11, 2):
    print(i, end=" ")
print()
for i in range(5, 0, -1):
    print(i, end=" ")
print()

print("--- 缩进决定归属 ---")
for i in range(3):
    print("圈里")
print("圈外")

print("--- 累加器 1到100 ---")
total = 0
for i in range(1, 101):
    total = total + i
print(total)

print("--- 变量记录表验证 ---")
total = 0
for i in range(1, 6):
    if i % 2 == 0:
        total = total + i
print(total)

print("--- 打印名字 5 次 ---")
name = "小码"
for _ in range(5):
    print("我是" + name)

print("--- 乘法口诀片段 ---")
for x in range(1, 4):
    for y in range(1, 4):
        print(x * y, end=" ")
    print()
