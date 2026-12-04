# 第17讲 列表入门
cars = ["车头", "运货车", "客车", "观景厢"]
print(cars[0])
print(cars[2])
print(cars[-1])
print(len(cars))

fruits = ["苹果", "香蕉", "橘子"]
print(fruits[0])
fruits[0] = "大苹果"
print(fruits)

for f in fruits:
    print(f)

scores = [92, 87, 76, 100, 68]
for i in range(len(scores)):
    print(f"第{i + 1}位同学：{scores[i]} 分")
