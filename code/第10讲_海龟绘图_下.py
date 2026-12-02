# 第10讲 海龟绘图（下）—— penup / pendown / goto / circle / pencolor
# 需要能弹出图形窗口的电脑；窗口关掉程序才结束。
import turtle

t = turtle.Turtle()
t.shape("turtle")
t.pensize(6)
t.speed(0)

print("=== 1. 画一个整圆 ===")
t.penup()
t.goto(-250, -140)
t.pendown()
t.pencolor("blue")
t.circle(50)

print("=== 2. 画一座向上的拱桥（半圆） ===")
t.penup()
t.goto(150, 50)
t.left(90)
t.pendown()
t.pencolor("purple")
t.circle(50, 180)

print("=== 3. 三层彩虹 ===")
# 第一道：红，半径 120
t.penup()
t.goto(120, -100)
t.left(180)
t.pendown()
t.pencolor("red")
t.circle(120, 180)

# 第二道：橙，半径 100
t.penup()
t.goto(100, -100)
t.left(180)
t.pendown()
t.pencolor("orange")
t.circle(100, 180)

# 第三道：黄，半径 80
t.penup()
t.goto(80, -100)
t.left(180)
t.pendown()
t.pencolor("yellow")
t.circle(80, 180)

print("=== 4. 加一个太阳 ===")
t.penup()
t.goto(-200, 140)
t.pendown()
t.pencolor("orange")
t.circle(40)

print("=== 5. 小房子：正方形墙 + 三角屋顶 + 圆窗 ===")
# 前面画完彩虹和太阳后，海龟头朝下；先左转 90°，让它朝右
t.left(90)

t.penup()
t.goto(150, -200)
t.pendown()
t.pencolor("green")
t.forward(200)
t.left(90)
t.forward(200)
t.left(90)
t.forward(200)
t.left(90)
t.forward(200)
t.left(90)

# 屋顶
t.penup()
t.goto(150, 0)
t.pendown()
t.pencolor("brown")
t.goto(250, 80)
t.goto(350, 0)
t.goto(150, 0)

# 圆窗
t.penup()
t.goto(220, -100)
t.pendown()
t.pencolor("blue")
t.circle(30)

# 门
t.penup()
t.goto(260, -200)
t.pendown()
t.pencolor("brown")
t.goto(260, -120)
t.goto(310, -120)
t.goto(310, -200)

t.hideturtle()
turtle.done()
