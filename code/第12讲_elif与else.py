# 第12讲 分支结构（下）—— elif / else / 嵌套 / random
import random

print("=== 1. if-else 及格判定 ===")
score = 55
if score >= 60:
    print("及格")
else:
    print("不及格")

print("=== 2. if-elif-else 等级 ===")
score = 85
if score >= 90:
    print("优秀")
elif score >= 60:
    print("及格")
else:
    print("不及格")

print("=== 3. 顺序很重要 ===")
score = 95
if score >= 60:
    print("及格")
elif score >= 90:
    print("优秀（这一行永远轮不到）")
else:
    print("不及格")

print("=== 4. 区间判断 ===")
score = 85
if 60 <= score < 90:
    print("中等")

print("=== 5. 嵌套 ===")
weather = "下雨"
if weather == "下雨":
    temperature = 15
    if temperature < 20:
        print("带伞，再穿外套")
    else:
        print("带伞就行")
else:
    print("不用带伞")

print("=== 6. 猜数字（模拟输入） ===")
secret = random.randint(1, 10)
guess = 7
print("测试用答案：", secret)
if guess == secret:
    print("恭喜，猜对了！")
elif guess > secret:
    print("偏大了，再试试～")
else:
    print("偏小了，再试试～")

print("=== 第1题 分数等级 ===")
score = 92
if score >= 90:
    print("优秀")
elif score >= 60:
    print("及格")
else:
    print("不及格")

print("=== 第2题 奇偶 ===")
number = 7
if number % 2 == 0:
    print("偶数")
else:
    print("奇数")

print("=== 第3题 穿衣建议 ===")
temperature = 12
if temperature < 0:
    print("羽绒服")
elif temperature < 15:
    print("外套")
elif temperature < 25:
    print("长袖")
else:
    print("短袖")

print("=== 第5题 猜数字 1-100 ===")
secret = random.randint(1, 100)
guess = 50
print("测试用答案：", secret)
if guess == secret:
    print("恭喜，猜对了！")
elif guess > secret:
    print("偏大了")
else:
    print("偏小了")

print("=== 第6题 心情匹配机 ===")
mood = "开心"
if mood == "开心":
    print("歌：《小跳蛙》")
    print("零食：冰淇淋")
elif mood == "难过":
    print("歌：《稻香》")
    print("零食：巧克力")
else:
    print("歌：《阳光总在风雨后》")
    print("零食：热牛奶")
