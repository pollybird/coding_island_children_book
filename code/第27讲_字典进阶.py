# 第27讲 字典进阶
pokedex = {
    "小火龙": {"属性": "火", "身高": 0.6, "技能": ["火花", "抓"]},
    "杰尼龟": {"属性": "水", "身高": 0.5, "技能": ["水枪"]}
}

print(pokedex["小火龙"])
print(pokedex["小火龙"]["属性"])
print(pokedex["小火龙"]["身高"])
print(pokedex["小火龙"]["技能"][0])

fire = pokedex["小火龙"]
print(fire["属性"])
print(fire["技能"])

pokedex["皮卡丘"] = {
    "属性": "电",
    "身高": 0.4,
    "技能": ["电击", "十万伏特"]
}
pokedex["小火龙"]["身高"] = 0.7
pokedex["小火龙"]["技能"].append("火焰旋涡")
print(pokedex["小火龙"])

team = [
    {"名字": "小火龙", "等级": 5},
    {"名字": "杰尼龟", "等级": 4},
    {"名字": "皮卡丘", "等级": 6}
]
for p in team:
    print(f"{p['名字']}：{p['等级']} 级")

pokedex.update({
    "皮卡丘": {"属性": "电", "身高": 0.4, "技能": ["电击"]}
})
pokedex["小火龙"].update({"身高": 0.7, "属性": "火"})
print(pokedex["皮卡丘"])

removed = pokedex.pop("杰尼龟")
print(removed)
print("杰尼龟" in pokedex)
print(pokedex.pop("超梦", "图鉴里没有"))

d = {"a": 1, "b": 2}
item = d.popitem()
print(item)
print(d)

for name, info in pokedex.items():
    print(f"{name}：{info['属性']}，身高 {info['身高']} 米")
    for skill in info["技能"]:
        print("  技能：", skill)

for name, info in pokedex.items():
    skills = "、".join(info["技能"])
    print(f"{name}：{info['属性']}，技能：{skills}")

name = "小火龙"
if name in pokedex:
    info = pokedex[name]
    print(f"名字：{name}")
    print(f"属性：{info['属性']}")
    print(f"身高：{info['身高']} 米")
    print("技能：" + "、".join(info["技能"]))
else:
    print("图鉴里没有这个名字")

words = {
    "apple": "苹果",
    "banana": "香蕉",
    "python": "蟒蛇"
}
for word, meaning in words.items():
    print(f"{word}：{meaning}")

word = "apple"
answer = "苹果"
if answer == words[word]:
    print("答对了！")
else:
    print("再想想，正确答案是：", words[word])
