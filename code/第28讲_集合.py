# 第27讲 集合
numbers = {1, 2, 2, 3, 3, 3}
print(numbers)

empty = set()
print(type(empty))
print(type({}))

colors = {"红", "绿", "蓝"}
print(colors)

names = {"小明", "小红"}
names.add("小刚")
print(names)
names.discard("小红")
print(names)
print("小明" in names)
print(len(names))

a = {1, 2, 3}
b = {3, 4, 5}
print(a & b)
print(a | b)
print(a - b)
print(a ^ b)

name_list = ["小明", "小红", "小明", "小刚", "小红"]
unique = set(name_list)
print(unique)
print(len(name_list))
print(len(unique))
print(list(unique))

python_club = {"小明", "小红", "小刚", "小美"}
art_club = {"小红", "小刚", "小丽"}
print("都报名：", python_club & art_club)
print("至少报一个：", python_club | art_club)
print("只报 Python：", python_club - art_club)
print("只报一个：", python_club ^ art_club)

tuple_set = {(1, 2), (3, 4)}
print(tuple_set)
