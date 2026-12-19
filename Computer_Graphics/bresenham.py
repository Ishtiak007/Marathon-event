import turtle

# Initialize screen
win = turtle.Screen()
win.title("Bresenham Line Algorithm")
win.setup(1000, 800)
win.setworldcoordinates(-50, -40, 50, 40)

# Turtle configuration
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.pensize(2)
pen.color("black")

# Create coordinate axes
pen.penup()
pen.goto(-400, 0)
pen.pendown()
pen.goto(400, 0)

pen.penup()
pen.goto(0, 400)
pen.pendown()
pen.goto(0, -400)
pen.penup()


# Function to display line pixels
def plot_line(pixel_points, line_color):
    pen.pensize(3)
    pen.pencolor(line_color)

    for index, position in enumerate(pixel_points):
        x, y = position
        pen.goto(x, y)

        pen.dot(10, "red")
        pen.write(f"({x},{y})")

        if index == 0:
            pen.pendown()


# Bresenham's line drawing method
def calculate_line(start_x, start_y, end_x, end_y):
    delta_x = end_x - start_x
    delta_y = end_y - start_y

    parameter = (2 * delta_y) - delta_x

    x = start_x
    y = start_y

    coordinates = []

    while x <= end_x:
        coordinates.append((x, y))

        if parameter < 0:
            parameter += 2 * delta_y
        else:
            y += 1
            parameter += 2 * (delta_y - delta_x)

        x += 1

    return coordinates


# Calculate line coordinates
line_points = calculate_line(20, 10, 30, 18)

# Display the generated line
plot_line(line_points, "blue")

win.exitonclick()