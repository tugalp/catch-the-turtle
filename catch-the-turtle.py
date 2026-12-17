import turtle
import random
game_ovr = False
screen = turtle.Screen()
screen.title("Catch The Frog")
scoreturtle = turtle.Turtle()
scoreturtle.penup()

countdownturtle = turtle.Turtle()

score = 0

scoreturtle.hideturtle()
scoreturtle.setpos(-30,300)
scoreturtle.write(f"Score {score}",move="False",align="center",font=("Arial",25,"bold"))





def make_turtle(x,y):
    t = turtle.Turtle()
    t.penup()
    t.shape("turtle")
    t.color("green")
    t.shapesize(2,2)
    t.teleport(x,y)
    def handle_click(x,y):
        global score
        score = score + 1
        global scoreturtle
        scoreturtle.clear()
        scoreturtle.setpos(-30,300)
        scoreturtle.write(f"Score {score}", move="False", align="center", font=("Arial", 25, "bold"))

    t.onclick(handle_click)
    turtle_list.append(t)
x_cordinate = [-350,-300,-250,-200,-150,-100,-50,0,50,100,150,200,250,300]
y_cordinate = [-350,-300,-250,-200,-150,-100,-50,0,50,100,150,200,250,300]
turtle_list = []



def setup_score_turtle():
    for x in x_cordinate:
        for y in y_cordinate:
            make_turtle(x, y)

def hide_turtle():
    for i in turtle_list:
        i.hideturtle()
def show_turtle():
    if game_ovr == False:
        hide_turtle()
        random.choice(turtle_list).showturtle()
        screen.ontimer(show_turtle, 200)
def count_down(timer):
    global game_ovr
    top_height = screen.window_height() / 2
    y = top_height * 0.9
    countdownturtle.hideturtle()
    countdownturtle.penup()
    countdownturtle.setpos(-30, 250)
    countdownturtle.write(f"Time: {timer}", move="False", align="center", font=("Arial", 25, "bold"))

    if timer > 0:
        countdownturtle.clear()
        countdownturtle.teleport(-30,250)
        countdownturtle.write(f"Time: {timer}", move="False", align="center", font=("Arial", 25, "bold"))
        screen.ontimer(lambda: count_down(timer-1), 1000)
    else:
        game_ovr = True
        countdownturtle.clear()
        hide_turtle()
        countdownturtle.teleport(-30,250)
        countdownturtle.write("Game Over",move="False",align="center",font=("Arial", 25, "bold"))

def timer_turtle():
    screen.ontimer(timer_turtle, 2000)
turtle.tracer(0)
setup_score_turtle()
hide_turtle()

show_turtle()
count_down(10)
turtle.tracer(1)
turtle.mainloop()