# 第16讲 函数进阶——全局变量、递归
print("=== 1. 全局变量：计分器 ===")
score = 0

def add_score(points):
    global score
    score = score + points

add_score(10)
add_score(5)
print(score)

print("=== 2. 只读全局变量 ===")
def show_score():
    print("当前分数：", score)

show_score()

print("=== 3. 函数调用函数 ===")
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

print("=== 4. 递归倒计时 ===")
def countdown(n):
    if n == 0:
        print("发射！")
        return
    print(n)
    countdown(n - 1)

countdown(5)

print("=== 5. 递归阶乘 ===")
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

print("=== 6. 递归求和 ===")
def total(n):
    if n == 1:
        return 1
    return n + total(n - 1)

print(total(100))

print("=== 7. 递归幂 ===")
def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)

print(power(2, 10))
