# 第25讲 字符串方法（下）
text = "小明 小红 小刚"
names = text.split()
print(names)
print(len(names))
print(names[0])
print(names.count("小红"))

line = "小明,92,小红,87"
parts = line.split(",")
print(parts)
print("python".split(","))

names2 = ["小明", "小红", "小刚"]
print("、".join(names2))
print(" ".join(names2))
print("".join(names2))

text2 = "python is fun"
words = text2.split()
print(words)
print(" ".join(words))

print("123".isdigit())
print("12a".isdigit())
print("abc".isalpha())
print("a1".isalpha())
print("   ".isspace())
print("".isspace())
print("3.14".isdigit())
print("-5".isdigit())

age = "12"
if age.isdigit():
    age = int(age)
    print("明年你", age + 1, "岁")
else:
    print("请输入数字")

sentence = "python is fun and python is easy"
words2 = sentence.split()
print("单词数：", len(words2))
print("python 出现：", words2.count("python"))

line2 = "92,87,76"
parts2 = line2.split(",")
total = 0
for p in parts2:
    total = total + int(p)
print("总分：", total)
print("平均分：", total / len(parts2))

name = "小明"
score = 92
print(f"{name}考了 {score} 分")
