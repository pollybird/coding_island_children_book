import sys
# 第5讲 数据类型 —— 配套可运行代码，从第一行跑到最后一行

print("=== 透视镜 type() ===")
print(type(42))
print(type(3.5))
print(type("猫"))
print(type("5"))
print(type(True))

print("=== 除法永远给小数 ===")
print(10 / 2)
print(type(10 / 2))

print("=== 类型不能乱牵 ===")
print(5 + 3)
print("5" + "3")
try:
    print("5" + 3)
except TypeError as e:
    print("TypeError:", e)

print("=== int() 钥匙 ===")
print(int("5") + 1)
print(int(3.9))

print("=== int('5.5') 会炸 ===")
try:
    print(int("5.5"))
except ValueError as e:
    print("ValueError:", e)

print("=== str() 钥匙 ===")
print("我今年" + str(9) + "岁")

print("=== f 字符串里能放算式 ===")
print(f"1 加 2 等于 {1 + 2}")

print("=== 回收第3讲的 input 坑 ===")
age_text = "9"
print(type(age_text))
try:
    print(age_text + 1)
except TypeError as e:
    print("TypeError:", e)
print(int(age_text) + 1)

print("=== 身高体重 BMI ===")
height = 1.45
weight = 32.5
bmi = weight / (height * height)
print(f"身高 {height} 米，体重 {weight} 公斤，BMI 约 {round(bmi, 1)}")

print("=== 布尔 ===")
print(5 > 3, type(5 > 3), 5 < 3)
try:
    exec("flag = true")
except NameError as e:
    print("true 小写会报 NameError:", e)

# 最后演示覆盖 print 和 del 恢复（放在文件末尾，避免影响前面的输出）
print("=== print 被覆盖后怎么救 ===")
print = 3
try:
    print("你好")
except TypeError as e:
    sys.stdout.write("覆盖后 TypeError: %s\n" % e)
del print
print("del 之后，print 回来了")
