import turtle
import random
import time

# Ekran ayarları
screen = turtle.Screen()
screen.title("Kaplumbağayı Yakala")
screen.bgcolor("lightblue")
screen.setup(width=600, height=600)

# Süre ve skor değişkenleri
score = 0
game_time = 20  # oyun süresi (saniye)
start_time = time.time()

# Skor yazısı
score_writer = turtle.Turtle()
score_writer.hideturtle()
score_writer.penup()
score_writer.goto(0, 260)
score_writer.write("Skor: 0", align="center", font=("Arial", 18, "bold"))

# Kaplumbağa
t = turtle.Turtle()
t.shape("turtle")
t.color("green")
t.penup()
t.speed(0)

# Rastgele konum fonksiyonu
def move_turtle():
    if time.time() - start_time < game_time:
        x = random.randint(-250, 250)
        y = random.randint(-250, 250)
        t.goto(x, y)
        screen.ontimer(move_turtle, 1000)  # 1 saniye sonra tekrar çağır
    else:
        t.hideturtle()
        score_writer.goto(0, 0)
        score_writer.write("OYUN BİTTİ!", align="center", font=("Arial", 24, "bold"))

# Tıklama fonksiyonu
def catch_turtle(x, y):
    global score
    if time.time() - start_time < game_time:
        score += 1
        score_writer.clear()
        score_writer.goto(0, 260)
        score_writer.write(f"Skor: {score}", align="center", font=("Arial", 18, "bold"))
        move_turtle()

# Tıklama olayı
t.onclick(catch_turtle)

# Oyunu başlat
move_turtle()

screen.mainloop()