import turtle
import random
import time

delay=0.1
sc=0            #ScoreCard
hs=0            #HigestScore
bodies=[]       #creating a body


#creating a screen
s=turtle.Screen()  #s mera reference variable hai in java [Screen s=new Screen()] likhte hai na 
s.title("Snake Game")
s.bgcolor("light blue")
s.setup(width=600,height=600)  #size of a screen
s.tracer(0)


#creating a head

head=turtle.Turtle()     #yeh na [Turtle head=new Turtle] or turtle likhna padega bcz usme hi screen speed shape yeh sab hai.
head.speed(0)
head.shape("circle")
head.color("blue")
head.fillcolor("red")
head.penup()
head.goto(0,0)
head.direction="right"



#creating a food

food=turtle.Turtle()
food.speed(0)
food.shape("square")
food.color("red")
food.fillcolor("green")
food.penup()
food.ht()    #hide turtle
food.goto(150,200)
food.st()   #show turtle



#creating a score board

sb=turtle.Turtle()
sb.penup()
sb.ht()
sb.goto(-250,250)
sb.write("Score:0     |    Highest Score:0")     #To print a score on th screen for the 1st time



#creating Funstion for moving in all directions

def moveUP():
    if head.direction!="down":
        head.direction="up"
    
def moveDown():
    if head.direction!="up":
        head.direction="down"

def moveLeft():
    if head.direction!="right":
        head.direction="left"

def moveRight():
    if head.direction!="left":
        head.direction="right"

def moveStop():
    if head.direction!="nonstop":
        head.direction="stop"
        
#event handling
s.listen()
s.onkey(moveUP,"Up")
s.onkey(moveDown,"Down")
s.onkey(moveLeft,"Left")
s.onkey(moveRight,"Right")
s.onkey(moveStop,"space")

#moving snake
def move():
    if head.direction=="up":
        y=head.ycor()
        head.sety(y+20)
    if head.direction=="left":
        x=head.xcor()
        head.setx(x-20)
    if head.direction=="down":
        y=head.ycor()
        head.sety(y-20)
    if head.direction=="right":
        x=head.xcor()
        head.setx(x+20)
#mainLoop

while True:
    s.update()                        #To update the screen jaise ki horizontal screen mer 300 left side hai or 300 right side,to 290 ke baad 20 se increase hooga screen exceed kr lega na isiliye sidha right se left screen meib aa jye snake.
    if head.xcor()>290:               #Checking collision with border
        head.setx(-290)

    if head.xcor()<-290:
        head.setx(290)
        
    if head.ycor()>290:
        head.sety(-290)

    if head.ycor()<-290:
        head.sety(290)

#check collision with food
    if head.distance(food)<20:         #agar mera snake 100 par pahucha to who 120 par jayega bcz 20 se increment ho raha h to food mera 110 pa hai to.
        x=random.randint(-290,290)     #mera food na kahi bhi jaye (5,5)(100,55) kahi bhi random jaye but (-290,290) ke andar hi
        y=random.randint(-290,290)
        food.goto(x,y)

#Increase the body of snake

        body=turtle.Turtle()
        body.speed(0)
        body.penup()
        body.shape("square")
        body.color("red")
        bodies.append(body)            #jab food khayega to uska body badhta jayega square shape mein isiliye append kiya


        sc=sc+100        #Increase the score
        #delay=delay-0.001              #agar train delay kam kregi to jldi pahucegi na isiliye initially delay 0.1 tha aab 0.1-0.001 kiya to thoda fast chalne lagega snake.
        delay = max(0.01, delay - 0.001)  
        

        if sc>hs:
            hs=sc     #update kiya score ko

        sb.clear()
        sb.write("Score:{}   | Highest Score:{}".format(sc,hs))
#moving Snake body
    for i in range(len(bodies)-1,0,-1):  # yaha namaan le body 5 hai ok to indexes 0,1,2,3,4 hoga na to (5-1) chalega jisee maine (bodies-1) likha hai
        x=bodies[i-1].xcor()             # or(4,0,-1) yaha na 0 inedex tak jayega harr baar -1 hoke
        y=bodies[i-1].ycor()             #ye wala part na 0 wale index ko chod ke aage ke har index ke liye hai joki 4 se 3 par ayega last wala part fir 3 wala 2 par ayega aise hi 2 wala 1st par ayega.       
        bodies[i].goto(x,y)
    if len(bodies)>0:                    # yeh wala part sirf 0 index ke liye hi likha hai  jo ki sidha body ki jagha lega
        x=head.xcor()
        y=head.ycor()
        bodies[0].goto(x,y)
    move()
#check collision with snake body
    for body in bodies:
        if body.distance(head)<20:
            time.sleep(1)
            head.goto(0,0)
            head.direction="stop"

#Hide body


            for body in bodies:
                body.ht()
            bodies.clear()
            sc=0
            delay=0.1
            sb.clear()
            sb.write("Score:{}  | Highest Score:{}".format(sc,hs))
    time.sleep(delay)
s.mainloop()

