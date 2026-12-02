# 第7讲 比较与逻辑运算符 —— 配套可运行代码
print("=== 六个比较符号 ===")
print(3 > 2, 3 < 2, 3 >= 3, 3 <= 2, 3 == 3, 3 != 3)

print("=== 比较的结果就是 bool ===")
print(type(3 > 2))

print("=== 三个真实结论 ===")
print("a" == "A")
print("3" == "3")
print(3 == "3")

print("=== 把 = 用在比较的位置 ===")
try:
    exec("x = 3\nif x = 3:\n    print('ok')")
except SyntaxError as e:
    print("SyntaxError:", e.msg)

print("=== and / or / not：游乐园门票 ===")
ticket = True
tall_enough = False
print(ticket and tall_enough)
print(ticket or tall_enough)
print(not tall_enough)
print((3 > 2) and (1 > 2))

print("=== 第4题 ===")
homework_done = True
weather_good = False
weekend = False
holiday = True
print(homework_done and weather_good)
print(weekend or holiday)
print(not weather_good)

print("=== 第5题 能不能进游乐园 ===")
ticket = True
height = 135
print(ticket and height >= 120)
ticket = True
height = 110
print(ticket and height >= 120)

print("=== 第6题 今天能不能出去玩 ===")
homework_done = True
weekend = False
holiday = True
print(homework_done and (weekend or holiday))
homework_done = False
print(homework_done and (weekend or holiday))

print("=== 反面示范：and 两边不像一个问题 ===")
height = 130
print("写错的写法给出：", height and 120)
print("正确写法：", (height >= 120) and (height <= 150))
