# 第21讲 列表别名与综合作品
import random

a = [1, 2, 3, 4]
b = a
b[0] = 5
print(a)
print(b)

a2 = [1, 2, 3, 4]
b2 = a2[:]
b2[0] = 5
print(a2)
print(b2)

a3 = [[1, 2], [3, 4]]
b3 = a3[:]
b3[0][0] = 99
print(a3)
print(b3)

names = ["小明", "小红", "小刚", "小美", "小亮", "小芳"]
print(f"今天有 {len(names)} 个人候选。")
for i in range(3):
    pick = random.choice(names)
    print(f"第 {i + 1} 次抽到：{pick}")

names2 = ["小明", "小红", "小刚", "小美", "小亮"]
days = ["周一", "周二", "周三", "周四", "周五"]
for i in range(len(days)):
    who = random.choice(names2)
    print(f"{days[i]} 值日：{who}")
