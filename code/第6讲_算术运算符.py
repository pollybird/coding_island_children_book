# 第6讲 算术运算符 —— 配套可运行代码
print("=== 四则：/ 永远给小数 ===")
print(3 + 4, 9 - 4, 3 * 4, 10 / 2)
print(type(10 / 2))

print("=== 分苹果：// 整份，% 剩下的 ===")
print(7 // 2, 7 % 2)
print(7 % 7, 3 ** 0)

print("=== 幂 ===")
print(2 ** 10, 3 ** 3)

print("=== 100 分钟换算 ===")
minutes = 100
print(f"{minutes // 60} 小时 {minutes % 60} 分钟")

print("=== 文字乘法：复印 ===")
print("哈" * 3)
print("-" * 10)

print("=== float() 钥匙 ===")
print(float("2.5") + 1)
print(float("2"))
try:
    print(float("abc"))
except ValueError as e:
    print("ValueError:", e)

print("=== 取整三兄弟 ===")
print(int(3.9), round(3.9), round(3.14159, 2), 7 // 2)
print("怪脾气：round(3.5) =", round(3.5), " round(2.5) =", round(2.5))

print("=== 优先级 ===")
print(2 + 3 * 4, (2 + 3) * 4)

print("=== 第5题 分糖果机 ===")
candies = 47
kids = 6
print(f"每人分到 {candies // kids} 颗")
print(f"还剩 {candies % kids} 颗")
print(f"剩下的再平分，每人还能多 {round(candies % kids / kids, 2)} 颗")

print("=== 第6题 文具店结账机 ===")
price = 3.25
num = 3
total = price * num
print(f"总价 {total} 元")
print(f"大约 {round(total, 1)} 元")
seconds = 200
print(f"播了 {seconds // 60} 分 {seconds % 60} 秒")

print("=== 报错演示 ===")
try:
    print(10 / 0)
except ZeroDivisionError as e:
    print("ZeroDivisionError:", e)
try:
    exec("print(10 // 0)", {})
except ZeroDivisionError as e:
    print("// 0 ->", e)
try:
    exec("print(10 % 0)", {})
except ZeroDivisionError as e:
    print("% 0 ->", e)
try:
    print("3" * "4")
except TypeError as e:
    print("TypeError:", e)
