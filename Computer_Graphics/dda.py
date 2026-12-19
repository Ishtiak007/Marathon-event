import turtle


# স্ক্রিন সেটআপ
screen = turtle.Screen()
screen.title("DDA Line Drawing Algorithm")
screen.setup(1000, 800)
# স্ক্রিনের কোঅর্ডিনেট সিস্টেম একটু বড় করে নিলাম যাতে (120, 90) পয়েন্ট ধরে
screen.setworldcoordinates(-20, -20, 150, 120)


t = turtle.Turtle()
t.speed(0)
t.hideturtle()


# X এবং Y অক্ষ (axis) ড্র করা
t.pencolor("black")
t.pensize(2)
t.penup(); t.goto(-100, 0); t.pendown(); t.goto(150, 0); t.penup() # X-axis
t.goto(0, -100); t.pendown(); t.goto(0, 150); t.penup() # Y-axis


# পিক্সেল পয়েন্টগুলো ড্র করার ফাংশন
def draw(points, color):
    t.pensize(3)
    t.pencolor(color)
    for i, (x, y) in enumerate(points):
        t.goto(x, y)
        t.dot(8, "red") # পিক্সেলগুলো লাল ডট দিয়ে মার্ক করবে
       
        # প্রতি পয়েন্টের কোঅর্ডিনেট লিখে দিচ্ছি (রাউন্ড করা মান)
        t.write(f"({x},{y})", font=("Arial", 8, "normal"))
       
        if i == 0:
            t.pendown()


# DDA অ্যালগরিদম লজিক
def dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
   
    # কত স্টেপ যেতে হবে তা নির্ণয় করা
    if abs(dx) > abs(dy):
        steps = abs(dx)
    else:
        steps = abs(dy)
       
    # প্রতি ধাপে x এবং y কতটুকু করে বাড়বে
    x_inc = dx / steps
    y_inc = dy / steps
   
    x = x1
    y = y1
    points = []
   
    # লুপ চালিয়ে পয়েন্টগুলো বের করা
    for i in range(steps + 1):
        # round() ব্যবহার করে দশমিককে পূর্ণসংখ্যায় আনা হচ্ছে
        points.append((round(x), round(y)))
       
        # x এবং y এর মান বাড়ানো
        x += x_inc
        y += y_inc
       
    return points


# ইনপুট এন্ডপয়েন্ট: (20, 30) থেকে (120, 90)
points = dda(20, 30, 120, 90)


# পয়েন্টগুলো প্লট করা
draw(points, "blue")


screen.exitonclick()

