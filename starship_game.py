import turtle
import time
import random

#Screen
pencere = turtle.Screen()
pencere.title("Starship Game")
pencere.bgcolor("black")
pencere.setup(width=800, height=600)
pencere.tracer(0)

skor = 0
vurulan_uzayli = 0
toplam_uzayli_siniri = 30
kalan_spawn = toplam_uzayli_siniri - 5 
oyun_aktif = True

#Ship
gemi = turtle.Turtle()
gemi.color("green")
gemi.shape("triangle")
gemi.penup()
gemi.speed(0)
gemi.goto(0, -250)
gemi.setheading(90)
gemi_hizi = 50

#Score Table
skor_yazi = turtle.Turtle()
skor_yazi.color("white")
skor_yazi.penup()
skor_yazi.hideturtle()
skor_yazi.goto(-370, 260)
skor_yazi.write("Score: 0  Kills: 0/30", align="left", font=("Courier", 14, "bold"))
panel = turtle.Turtle()
panel.color("white")
panel.penup()
panel.hideturtle()

#Bullet
mermi = turtle.Turtle()
mermi.color("yellow")
mermi.shape("triangle")
mermi.shapesize(stretch_wid=0.5, stretch_len=0.5)
mermi.penup()
mermi.speed(0)
mermi.setheading(90)
mermi.hideturtle()
mermi_hizi = 20
mermi_durumu = "hazir"

#Enemies
dusmanlar = []
for i in range(5):
    uzayli = turtle.Turtle()
    uzayli.color("red")
    uzayli.shape("circle")
    uzayli.penup()
    uzayli.speed(0)
    uzayli.goto(random.randint(-350, 350), random.randint(150, 250))
    uzayli.dx = random.choice([-2, -1.5, 1.5, 2])
    uzayli.dy = random.uniform(-0.9, -0.5)
    dusmanlar.append(uzayli)

#Move Functions
def move_left():
    if oyun_aktif:
        x = gemi.xcor()
        if x > -350:
            x -= gemi_hizi
        gemi.setx(x)

def move_right():
    if oyun_aktif:
        x = gemi.xcor()
        if x < 350:
            x += gemi_hizi
        gemi.setx(x)

def ates_et():
    global mermi_durumu
    if oyun_aktif and mermi_durumu == "hazir":
        mermi_durumu = "ateslendi"
        mermi.goto(gemi.xcor(), gemi.ycor() + 10)
        mermi.showturtle()

#Keyboard
pencere.listen()
pencere.onkeypress(move_left, "a")
pencere.onkeypress(move_right, "d")
pencere.onkeypress(ates_et, "space")


while oyun_aktif:
    time.sleep(0.01)
    pencere.update()
    if mermi_durumu == "ateslendi":
        mermi.sety(mermi.ycor() + mermi_hizi)
    if mermi.ycor() > 280:
        mermi.hideturtle()
        mermi_durumu = "hazir"
    for uzayli in dusmanlar:
        uzayli.setx(uzayli.xcor() + uzayli.dx)
        uzayli.sety(uzayli.ycor() + uzayli.dy)       
        if uzayli.xcor() > 370 or uzayli.xcor() < -370:
            uzayli.dx *= -1
        if mermi_durumu == "ateslendi" and mermi.distance(uzayli) < 20:
            # Mermiyi sıfırla
            mermi.hideturtle()
            mermi_durumu = "hazir"
            mermi.goto(0, -400)
            if uzayli.ycor() > 100:
                puan = 30
            elif uzayli.ycor() > -50:
                puan = 20
            else:
                puan = 10  
            skor += puan
            vurulan_uzayli += 1           
            skor_yazi.clear()
            skor_yazi.write(f"Score: {skor}  Kills: {vurulan_uzayli}/{toplam_uzayli_siniri}", align="left", font=("Courier", 14, "bold"))
            if vurulan_uzayli == toplam_uzayli_siniri:
                panel.goto(0, 0)
                panel.color("cyan")
                panel.write("YOU WIN!", align="center", font=("Courier", 40, "bold"))
                oyun_aktif = False
                break

            if kalan_spawn > 0:
                uzayli.goto(random.randint(-350, 350), random.randint(200, 250))
                uzayli.dx = random.choice([-2, -1.5, 1.5, 2])
                uzayli.dy = random.uniform(-0.9, -0.5)
                kalan_spawn -= 1
            else:
                uzayli.hideturtle()
                uzayli.goto(2000, 2000)        
       
        if uzayli.distance(gemi) < 20 or uzayli.ycor() < -260:
            gemi.color("red")
            panel.goto(0, 0)
            panel.color("red")
            panel.write("GAME OVER", align="center", font=("Courier", 40, "bold"))
            oyun_aktif = False
            break

while True:
    pencere.update()