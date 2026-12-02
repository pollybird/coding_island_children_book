# 第22讲 字符串基础与切片
word = "Python"

print(word[0])
print(word[3])
print(word[-1])
print(word[-2])
print(len(word))

print(word[1:4])
print(word[:3])
print(word[2:])
print(word[-3:])
print(word[1:100])
print(word[100:])
print(word[::-1])

for ch in word:
    print(ch)

for i in range(len(word)):
    print(f"第{i + 1}个字符是 {word[i]}")

print("th" in word)
print("Py" in word)
print("Java" in word)

new_word = "J" + word[1:]
print(new_word)
print(word)

sentence = "上海自来水来自海上"
print(sentence == sentence[::-1])

print("Python" == "Python"[::-1])
