# 第19讲 列表方法
fruits = ["苹果", "香蕉", "橘子"]
fruits.append("葡萄")
print(fruits)
fruits.insert(1, "西瓜")
print(fruits)

fruits.remove("香蕉")
print(fruits)
last = fruits.pop()
print(last)
print(fruits)

scores = [88, 95, 72, 95]
scores.sort()
print(scores)
scores.sort(reverse=True)
print(scores)
scores.reverse()
print(scores)

scores = [88, 95, 72, 95]
print(scores.count(95))
print(scores.index(95))
print(95 in scores)
print(100 in scores)

todo = ["写作业", "练琴"]
todo.append("读英语")
todo.insert(1, "收拾书包")
todo.remove("练琴")
done = todo.pop(0)
print("做完：", done)
print("剩下：", todo)
