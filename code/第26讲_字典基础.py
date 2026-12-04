# 第25讲 字典基础
student = {
    "姓名": "小明",
    "年龄": 10,
    "城市": "上海"
}
print(student["姓名"])
print(student["年龄"])

d = {"a": 1, "a": 2}
print(d)

student2 = {
    "姓名": "小明",
    "年龄": 10,
    "爱好": ["画画", "骑车"],
    "同桌": {"姓名": "小红", "年龄": 10}
}
print(student2)

locations = {(0, 0): "起点", (1, 2): "宝箱"}
print(locations[(1, 2)])

scores = {"小明": 92, "小红": 87, "小刚": 76}
print(scores["小明"])
print(scores.get("小强"))
print(scores.get("小强", 0))
print("小明" in scores)
print(92 in scores)
print(len(scores))

scores["小美"] = 100
scores["小明"] = 95
del scores["小刚"]
removed = scores.pop("小红")
print(removed)
print(scores)

for name in scores:
    print(name)

for score in scores.values():
    print(score)

for name, score in scores.items():
    print(f"{name}：{score} 分")

scores = {"小明": 92, "小红": 87, "小刚": 76}
name = "小红"
if name in scores:
    print(f"{name}：{scores[name]} 分")
else:
    print("没有找到这个名字")
