# 第8讲 顺序结构 —— 配套可运行代码
print("=== 记账器（模拟输入） ===")
income = 50
expense = 18
balance = income - expense
print(f"收入 {income} 元，支出 {expense} 元，结余 {balance} 元")

print("=== 变量追踪表：答案应为 17 ===")
price = 5
count = 3
total = price * count
total = total + 2
print(total)

print("=== 坑一：单位不统一（不报错但错） ===")
income = 50
expense = 1800
print("错的写法结果：", income - expense)

print("=== 坑二：先算后取值（拍照片不是装监控） ===")
a = 10
b = 3
c = a * b
a = 100
print("c =", c)

print("=== 第1题 追踪表：答案应为 13 ===")
x = 4
y = x * 2
x = x + 1
z = x + y
print(z)

print("=== 第2题 排序：正确顺序应输出 15 ===")
price = 5
count = 3
total = price * count
print(total)

print("=== 第3题 升级版记账器（模拟输入） ===")
income = 50
expense = 18
last_month = 120
balance = last_month + income - expense
print(f"上月结余 {last_month} + 本月收入 {income} - 本月支出 {expense} = 现在总共 {balance} 元")

print("=== 第4题 陷阱题：输出 25 ===")
a = 12
b = 8
c = 5
total = a + b
a = 100
total = total + c
print(total)

print("=== 第5题 成绩单（模拟输入） ===")
chinese = 92
math = 88
english = 95
total_score = chinese + math + english
average = total_score / 3
print("\n===== 成绩单 =====")
print(f"语文：{chinese}")
print(f"数学：{math}")
print(f"英语：{english}")
print(f"总分：{total_score}")
print(f"平均分：{round(average, 1)}")
print("==================")

print("=== 第6题 拍照不是监控：为什么是 40 不是 50 ===")
price = 8
count = 5
total = price * count
price = 10
print("涨价前算出的 total =", total)
print("改成先涨价再算 =", 10 * count)
