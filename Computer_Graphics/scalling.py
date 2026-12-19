import turtle

# Set up the drawing screen
window = turtle.Screen()
window.title("2D Scaling Transformation")
window.setup(width=800, height=600)
window.setworldcoordinates(-200, -200, 300, 300)

# Initialize drawing pen
pen = turtle.Turtle()
pen.speed(2)
pen.pensize(2)

# Draw coordinate axes
pen.color("gray")

pen.penup()
pen.goto(-200, 0)
pen.pendown()
pen.goto(300, 0)

pen.penup()
pen.goto(0, -200)
pen.pendown()
pen.goto(0, 300)
pen.penup()


# Function to draw a triangle or polygon
def create_shape(coordinates, color):
    pen.color(color)
    pen.penup()
    pen.goto(coordinates[0])
    pen.pendown()

    pen.begin_fill()

    for position in coordinates[1:]:
        pen.goto(position)

    pen.goto(coordinates[0])
    pen.end_fill()
    pen.penup()


# Function to apply scaling transformation
def scaling_transformation(shape, scale_x, scale_y):
    transformed = []

    for x_coordinate, y_coordinate in shape:
        updated_x = x_coordinate * scale_x
        updated_y = y_coordinate * scale_y

        transformed.append((updated_x, updated_y))

    return transformed


# Original triangle vertices
triangle = [
    (-40, -40),
    (40, -40),
    (0, 60)
]

# Draw original triangle
create_shape(triangle, "black")

# Define scaling factors
scale_x = 1.5
scale_y = 2.0

# Generate scaled triangle coordinates
larger_triangle = scaling_transformation(
    triangle, scale_x, scale_y
)

# Draw the scaled triangle
create_shape(larger_triangle, "red")

window.exitonclick()