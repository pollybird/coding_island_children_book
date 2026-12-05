# 第29讲 阶段项目：单词抽认卡 + 计分板

cards = [
    {"word": "apple", "meaning": "苹果"},
    {"word": "banana", "meaning": "香蕉"},
    {"word": "orange", "meaning": "橙子"},
    {"word": "grape", "meaning": "葡萄"},
    {"word": "python", "meaning": "蟒蛇"}
]

score = {"答对": 0, "答错": 0}
wrong_cards = []


def ask_card(card):
    """问一张卡：答对返回 True，答错返回 False。"""
    answer = input(f"{card['word']} 的中文意思是？").strip()

    if answer == card["meaning"]:
        print("答对了！")
        return True
    else:
        print("正确答案是：", card["meaning"])
        return False


def show_score(score):
    """打印计分板。"""
    total = score["答对"] + score["答错"]
    print()
    print("===== 计分板 =====")
    print("答对：", score["答对"], "题")
    print("答错：", score["答错"], "题")
    print("一共：", total, "题")


for card in cards:
    if ask_card(card):
        score["答对"] = score["答对"] + 1
    else:
        score["答错"] = score["答错"] + 1
        wrong_cards.append(card["word"])

show_score(score)

if wrong_cards:
    print("需要复习：", "、".join(wrong_cards))
else:
    print("全对，太棒了！")
