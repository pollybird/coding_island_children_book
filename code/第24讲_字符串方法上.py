# 第24讲 字符串方法（上）
s = "hello python"

print(s.upper())
print(s.lower())
print(s.title())
print(s.capitalize())
print(s)

raw = "   python   "
print(f"[{raw.strip()}]")
print(f"[{raw.lstrip()}]")
print(f"[{raw.rstrip()}]")
print(f"[{raw}]")

text = "我喜欢吃苹果，苹果很甜"
print(text.replace("苹果", "香蕉"))
print(text)

text2 = "python is fun, python is easy"
print(text2.find("python"))
print(text2.rfind("python"))
print(text2.find("java"))
print(text2.index("python"))
print(text2.count("python"))

print(text2.startswith("python"))
print(text2.endswith("easy"))
print(text2.endswith("java"))

raw2 = "  PyThOn  "
print(raw2.strip().lower())
print("  PyThOn  ".strip().lower().replace("py", "java"))

print("py thon".strip())
print("py thon".replace(" ", ""))

name = "  小明  ".strip()
print(f"欢迎你，{name}！")

city = "  shanghai  ".strip().title()
print(f"城市：{city}")
