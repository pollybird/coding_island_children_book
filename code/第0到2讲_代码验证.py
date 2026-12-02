
print("[L0] 第一行咒语")
print("Hello, 代码岛!")
print("你好，代码岛！")
print(3 + 5)
print("3 + 5")

print("[L0] 名片")
print("===== 名片 =====")
print("姓名\t小码")
print("==============")

print("[L0] 日期")
print("我叫小码")
print("今天是 2026 年 11 月 29 日")

print("[L0] 星号方框")
print("****")
print("*  *")
print("*  *")
print("****")

print("[L0] 空行 print()")
print("第一行")
print()
print("第三行")

print("[L2] 三题")
print("1 + 1")
print(1 + 1)
print("Python" + "3")

print("[L2] 缩进分支（伪代码改可运行版）")
today = "小码"
if today == "小码":
    print("认真打扫")
    print("发奖状")

print("[L2] 中文引号报错现场")
try:
    exec('print(\u201c你好\u201d)')
except SyntaxError as e:
    print("SyntaxError:", e.msg)

print("[L2] 大小写报错现场")
try:
    Print("你好")
except NameError as e:
    print("NameError:", e)

print("[L2] py2 写法报错现场")
try:
    exec('print "\u4f60\u597d"')
except SyntaxError as e:
    print("SyntaxError:", e.msg)

print("[L1] 1加到100算法")
total = 0
cur = 1
for _ in range(100):
    total = total + cur
    cur = cur + 1
print(total)
