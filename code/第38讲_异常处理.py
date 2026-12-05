# 第38讲 异常处理：给程序装上保险丝

while True:
    try:
        a = int(input("第一个数："))
        b = int(input("第二个数："))
        result = a / b
    except ValueError:
        print("请输入数字！")
    except ZeroDivisionError:
        print("除数不能为 0！")
    else:
        print("结果：", result)
    finally:
        print("---- 这一轮结束 ----")

    again = input("再来一次？(y/n)").strip().lower()
    if again != "y":
        break

print("程序结束，再见！")
