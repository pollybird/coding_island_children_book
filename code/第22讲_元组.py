# 第22讲 元组——不能改的火车车厢
point = (3, 5)
rgb = (255, 128, 0)
week = ("周一", "周二", "周三", "周四", "周五")

print(point)
print(rgb)
print(week)

print(type((5)))
print(type((5,)))
print(len(()))

print(week[0])
print(week[-1])
print(week[1:3])
print(len(week))

for day in week:
    print(day)

print("周三" in week)

x, y = point
print(x, y)

a = 1
b = 2
a, b = b, a
print(a, b)

def get_point():
    return (3, 5)

gx, gy = get_point()
print(gx, gy)

t = (1, 2, 3)
lst = list(t)
lst.append(4)
t2 = tuple(lst)
print(t2)

print("=== 8. 锁的是位置，不是车厢里的东西 ===")
box = ([1, 2], "苹果")
box[0].append(3)
print(box)                      # ([1, 2, 3], '苹果')
# box[0] = [9]                  # 取消注释会报 TypeError：位置被锁住
