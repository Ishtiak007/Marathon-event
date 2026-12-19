import turtle

# Initialize drawing window
window = turtle.Screen()
window.title("2D Translation Transformation")
window.setup(width=800, height=600)
window.setworldcoordinates(-300, -300, 500, 400)

# Create turtle object
pen = turtle.Turtle()
pen.speed(2)
pen.pensize(2)

# Draw coordinate axes
pen.color("gray")

pen.penup()
pen.goto(-300, 0)
pen.pendown()
pen.goto(500, 0)

pen.penup()
pen.goto(0, -300)
pen.pendown()
pen.goto(0, 400)
pen.penup()


# Function for drawing a filled polygon
def display_polygon(vertices, fill_color):
    pen.color(fill_color)
    pen.penup()
    pen.goto(vertices[-1])
    pen.pendown()

    pen.begin_fill()

    for vertex in vertices:
        pen.goto(vertex)

    pen.end_fill()
    pen.penup()


# Function to perform translation
def apply_translation(shape, move_x, move_y):
    result = []

    for point_x, point_y in shape:
        shifted_x = point_x + move_x
        shifted_y = point_y + move_y
        result.append((shifted_x, shifted_y))

    return result


# Define the initial triangle
triangle = [(-40, -40), (40, -40), (0, 60)]

# Display the original triangle
display_polygon(triangle, "black")

# Set translation values
move_x = 200
move_y = 200

# Calculate translated coordinates
new_triangle = apply_translation(triangle, move_x, move_y)

# Display the translated triangle
display_polygon(new_triangle, "blue")

window.exitonclick()