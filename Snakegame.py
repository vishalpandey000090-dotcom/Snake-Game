# Snake Game - Desktop Version (Legacy)
import turtle
import random
import time

delay = 0.1
sc = 0            # ScoreCard
hs = 0            # HighestScore
bodies = []       # creating a body

# creating a screen
try:
    s = turtle.Screen()
    s.title("Snake Game")
    s.bgcolor("light blue")
    s.setup(width=600, height=600)
    s.tracer(0)

    # creating a head
    head = turtle.Turtle()
    head.speed(0)
    head.shape("circle")
    head.color("blue")
    head.fillcolor("red")
    head.penup()
    head.goto(0, 0)
    head.direction = "right"

    # creating a food
    food = turtle.Turtle()
    food.speed(0)
    food.shape("square")
    food.color("red")
    food.fillcolor("green")
    food.penup()
    food.ht()
    food.goto(150, 200)
    food.st()

    # creating a score board
    sb = turtle.Turtle()
    sb.penup()
    sb.ht()
    sb.goto(-250, 250)
    sb.write("Score:0     |    Highest Score:0", font=("Courier", 14, "normal"))

    # Functions for moving in all directions
    def moveUP():
        if head.direction != "down":
            head.direction = "up"

    def moveDown():
        if head.direction != "up":
            head.direction = "down"

    def moveLeft():
        if head.direction != "right":
            head.direction = "left"

    def moveRight():
        if head.direction != "left":
            head.direction = "right"

    def moveStop():
        head.direction = "stop"

    # event handling
    s.listen()
    s.onkey(moveUP, "Up")
    s.onkey(moveDown, "Down")
    s.onkey(moveLeft, "Left")
    s.onkey(moveRight, "Right")
    s.onkey(moveStop, "space")

    def move():
        if head.direction == "up":
            head.sety(head.ycor() + 20)
        if head.direction == "left":
            head.setx(head.xcor() - 20)
        if head.direction == "down":
            head.sety(head.ycor() - 20)
        if head.direction == "right":
            head.setx(head.xcor() + 20)

    # mainLoop
    while True:
        s.update()

        # Checking collision with border
        if head.xcor() > 290:
            head.setx(-290)
        if head.xcor() < -290:
            head.setx(290)
        if head.ycor() > 290:
            head.sety(-290)
        if head.ycor() < -290:
            head.sety(290)

        # check collision with food
        if head.distance(food) < 20:
            food.goto(random.randint(-290, 290), random.randint(-290, 290))

            # Increase the body of snake
            body = turtle.Turtle()
            body.speed(0)
            body.penup()
            body.shape("square")
            body.color("red")
            bodies.append(body)

            sc = sc + 100
            delay = max(0.01, delay - 0.001)

            if sc > hs:
                hs = sc

            sb.clear()
            sb.write("Score:{}   | Highest Score:{}".format(sc, hs), font=("Courier", 14, "normal"))

        # moving Snake body
        for i in range(len(bodies) - 1, 0, -1):
            bodies[i].goto(bodies[i-1].xcor(), bodies[i-1].ycor())
        
        if len(bodies) > 0:
            bodies[0].goto(head.xcor(), head.ycor())
        
        move()

        # check collision with snake body
        for body in bodies:
            if body.distance(head) < 20:
                time.sleep(1)
                head.goto(0, 0)
                head.direction = "stop"

                for b in bodies:
                    b.ht()
                bodies.clear()
                sc = 0
                delay = 0.1
                sb.clear()
                sb.write("Score:{}  | Highest Score:{}".format(sc, hs), font=("Courier", 14, "normal"))
        
        time.sleep(delay)

except turtle.Terminator:
    pass
except Exception as e:
    print(f"Game closed: {e}")

