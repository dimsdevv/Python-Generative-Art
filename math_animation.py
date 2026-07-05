import turtle
import math
import colorsys

# Setup layar
screen = turtle.Screen()
screen.setup(width=1000, height=800)
screen.bgcolor("#03030a") # Warna dasar sangat gelap dengan sentuhan biru navy pekat
screen.title("Cinematic Mathematical Animation")

# Pengaturan kecepatan animasi (tracer mengatur frame render untuk cinematic feel)
# Render setiap 2 step, dengan jeda 20ms per frame agar terlihat seperti sedang melukis
screen.tracer(2, 20) 

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

# Teks pengantar yang elegan
t.penup()
t.goto(0, -360)
t.color("#4a4a6a")
t.write("M a t h e m a t i c a l   E l e g a n c e", align="center", font=("Inter", 14, "normal"))
t.goto(0, 0)
t.pendown()

# Parameter Matematika untuk Maurer Rose
radius = 320
n = 6    # Jumlah daun (petals factor)
d = 71   # Jarak sudut (degrees factor) yang menciptakan efek jaring
hue = 0.55 # Mulai dari warna kebiruan/cyan

# FASE 1: Menggambar jaring-jaring geometris bagian dalam (Garis tipis bercahaya)
t.width(1)
for i in range(361):
    # Rumus Maurer Rose
    k = i * d * math.pi / 180
    r = radius * math.sin(n * k)
    x = r * math.cos(k)
    y = r * math.sin(k)
    
    # Transisi warna yang sangat halus: Biru -> Ungu -> Pink -> Emas
    rgb = colorsys.hsv_to_rgb(hue, 0.8, 0.9)
    t.color(rgb)
    hue = (hue + 0.002) % 1.0
    
    t.goto(x, y)

t.penup()

# FASE 2: Menggambar garis batas (The continuous Rose curve) sebagai Outline yang tebal
t.width(3)
hue = 0.8 # Mulai dari Pink keemasan

for i in range(361):
    # Rumus Rose Curve standar
    k = i * math.pi / 180
    r = radius * math.sin(n * k)
    x = r * math.cos(k)
    y = r * math.sin(k)
    
    rgb = colorsys.hsv_to_rgb(hue, 0.9, 1.0)
    t.color(rgb)
    hue = (hue + 0.001) % 1.0
    
    if i == 0:
        t.goto(x, y)
        t.pendown()
    else:
        t.goto(x, y)

# FASE 3: Kilauan / Titik Fokus di bagian tengah (Glow)
t.penup()
for i in range(15, 0, -3):
    t.goto(0, -i)
    # Warna putih transparan secara gradasi (mengandalkan fill)
    gray_val = int((15 - i) / 15 * 255)
    hex_color = "#{:02x}{:02x}{:02x}".format(gray_val, gray_val, gray_val)
    t.color(hex_color)
    t.begin_fill()
    t.circle(i)
    t.end_fill()

# Update layar sekali lagi di akhir untuk memastikan tidak ada yang terpotong
screen.update()

turtle.done()
