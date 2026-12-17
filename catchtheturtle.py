import turtle
import random
from tkinter import mainloop

puan = 0
sayac = 20

mytime = turtle.Turtle()
myscore = turtle.Turtle()
myplayer = turtle.Turtle()
turtle_screen = turtle.Screen()

myplayer.shape("turtle")
myplayer.color("dark green")
myplayer.shapesize(2.5,2.5)

turtle_screen.title("Catch The Turtle")

mytime.ht()
myscore.ht()

mytime.teleport(-90, 300)
myscore.teleport(-100,350)

myscore.write(f"Score: {puan}",font=("Arial",25,"bold"))
mytime.write(f"Time: {sayac}",font=("Arial",20,"bold"))


def reverseturtleclick():
    turtleclick = False


def turtleclick(x,y):
    global puan
    puan = puan + 1
    myscore.clear()
    myscore.write(f"Score: {puan}",font=("Arial",25,"bold"))


def turtle_oyun(sayac:int = 20):
    mytime.write(f"Time: {sayac}", font=("Arial", 20, "bold"))
    while sayac > 0:
        myplayer.onclick(turtleclick)
        turtle_screen.delay(150)

        sayac -= 1

        myplayer.teleport(random.randint(-100,100),random.randint(-400,400))
        mytime.clear()

        mytime.write(f"Time: {sayac}",font=("Arial",20,"bold"))

        if sayac == 0:
            myplayer.hideturtle()
            mytime.clear()

            mytime.write("Game Over",font=("Arial",20,"bold"))
            myplayer.onclick(reverseturtleclick())
            break
        else:

            pass



turtle_oyun()
turtle.mainloop()#delay veya time.sleep bunu bloke eder ama ontimer ETMEZ