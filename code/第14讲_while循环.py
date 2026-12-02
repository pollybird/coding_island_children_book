# 第14讲 循环结构（下）—— while / break / continue
print("=== 1. while 倒计时 ===")
count = 5
while count > 0:
    print(count)
    count = count - 1
print("发射！")

print("=== 2. while 求 1 到 100 的和 ===")
n = 1
total = 0
while n <= 100:
    total = total + n
    n = n + 1
print(total)

print("=== 3. break：遇到 3 就停 ===")
for i in range(1, 6):
    if i == 3:
        break
    print(i)

print("=== 4. continue：跳过 3 ===")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

print("=== 5. 哨兵值 -1（模拟输入） ===")
fake_scores = [80, 90, 70, -1]
index = 0
total = 0
count = 0
while True:
    score = fake_scores[index]
    index = index + 1

    if score == -1:
        break

    total = total + score
    count = count + 1

print("总分：", total, "平均分：", total / count)

print("=== 6. 猜数字完整版（模拟输入） ===")
secret = 31  # 演示用固定答案；正文里用 random.randint(1, 100)
tries = 0
fake_guesses = [50, 25, 31]

while True:
    if tries >= len(fake_guesses):
        print("模拟输入用完了，答案是", secret)
        break

    guess = fake_guesses[tries]
    tries = tries + 1
    print(f"第 {tries} 次猜：{guess}")

    if guess == secret:
        print("猜对了")
        break
    elif guess > secret:
        print("偏大了")
    else:
        print("偏小了")

print("=== 7. 九九乘法表 ===")
for row in range(1, 10):
    for col in range(1, row + 1):
        print(f"{col}×{row}={col*row}", end="  ")
    print()
