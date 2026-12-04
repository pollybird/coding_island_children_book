# 第16讲 函数进阶（上）——全局变量、函数组合与lambda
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

print("=== 3. 用参数和返回值代替 global ===")


def add_points(score, points):
    return score + points


score = add_points(score, 20)
print(score)

print("=== 4. 函数调用函数 ===")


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

print("=== 5. 函数组合 ===")


def double_number(n):
    return n * 2


def quadruple(n):
    return double_number(double_number(n))


print(quadruple(5))

print("=== 6. lambda：一行小函数 ===")
double = lambda n: n * 2
add = lambda a, b: a + b

print(double(4))
print(add(2, 3))
