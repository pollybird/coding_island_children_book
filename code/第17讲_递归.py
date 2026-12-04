# 第17讲 函数进阶（下）——递归与会自己叫自己的函数
print("=== 1. 递归倒计时 ===")


def countdown(n):
    if n == 0:
        print("发射！")
        return
    print(n)
    countdown(n - 1)


countdown(5)

print("=== 2. 递归阶乘 ===")


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


print(factorial(5))

print("=== 3. 递归求和 ===")


def total(n):
    if n <= 1:
        return n
    return n + total(n - 1)


print(total(100))

print("=== 4. 递归幂 ===")


def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)


print(power(2, 10))
