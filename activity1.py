import turtle
turtle.Screen().bgcolor("skyblue")
sc = turtle.Screen()
sc.setup(350,500)
turtle.title("Welcome to turtle window")
board = turtle.Turtle()
for i in range(4):
    board.forward(200)
    board.left(90)
    i = i+1