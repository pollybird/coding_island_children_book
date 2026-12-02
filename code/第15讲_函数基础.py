# 第15讲 函数基础——把一段代码录成一张技能卡
print("=== 1. 第一张技能卡 ===")
def say_hello():
    print("你好，欢迎来到代码岛！")

say_hello()
say_hello()

print("=== 2. 参数 ===")
def greet(name):
    print(f"你好，{name}！")

greet("小明")
greet("小红")

def make_juice(fruit, size):
    return f"{size}杯{fruit}汁"

print(make_juice("苹果", "大"))
print(make_juice("橙子", "小"))

print("=== 3. 返回值 ===")
def add(a, b):
    return a + b

print(add(2, 3))
print(add(10, 20) * 2)

print("=== 4. print vs return ===")
def add_print(a, b):
    print(a + b)

def add_return(a, b):
    return a + b

add_print(2, 3)
result = add_print(2, 3)
print("result =", result)
print("add_return =", add_return(2, 3))

print("=== 5. 局部变量 ===")
def make_cup(fruit):
    cup = fruit + "汁"
    return cup

print(make_cup("葡萄"))
# print(cup)  # 取消注释会触发 NameError

print("=== 6. 成绩等级 ===")
def grade(score):
    if score >= 90:
        return "优秀"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"

print(grade(95))
print(grade(72))
print(grade(50))

print("=== 7. 密码门 ===")
def check_password(password):
    if password == "python123":
        return True
    else:
        return False

print(check_password("python123"))
print(check_password("123456"))
