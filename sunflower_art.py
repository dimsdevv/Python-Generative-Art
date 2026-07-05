import turtle
import math
import random

screen = turtle.Screen()
screen.setup(width=1000, height=800)
screen.bgcolor("#081C34") # Biru malam gelap
screen.title("Vincent van Gogh's Sunflowers - Generative Art")
# Animasi akan diupdate setiap 100 goresan (membuat proses melukis terlihat cepat tapi tetap bisa dinikmati)
screen.tracer(100, 0) 

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

def draw_background():
    """Menggambar latar belakang bergaya lukisan impresionisme (Vincent van Gogh)"""
    colors = ["#13375C", "#1D4E89", "#0B2545", "#2B6BB0", "#144573"]
    # 4000 goresan kuas acak yang mengikuti arah pusaran (flow field)
    for _ in range(4000):
        x = random.randint(-600, 600)
        y = random.randint(-500, 500)
        
        # Efek pusaran matematika
        angle = math.sin(x * 0.005) * math.cos(y * 0.005) * 360
        
        t.penup()
        t.goto(x, y)
        t.setheading(angle)
        t.color(random.choice(colors))
        t.pensize(random.randint(3, 8))
        t.pendown()
        
        # Goresan melengkung
        t.circle(random.randint(30, 80), random.randint(15, 40))

def draw_leaf(x, y, heading, scale):
    """Menggambar daun dengan teknik poligon melengkung"""
    t.penup()
    t.goto(x, y)
    t.setheading(heading - 45)
    t.color("#2A4214", "#4A6E24")
    t.pensize(2)
    t.pendown()
    t.begin_fill()
    t.circle(120 * scale, 90)
    t.left(90)
    t.circle(120 * scale, 90)
    t.end_fill()

def draw_petal_layer(x, y, scale, num_petals, radius_mult, angle, color1, color2, offset=0):
    """Menggambar satu lapisan kelopak bunga yang melingkar"""
    for i in range(num_petals):
        t.penup()
        t.goto(x, y)
        base_heading = i * (360 / num_petals) + offset + random.uniform(-4, 4)
        t.setheading(base_heading - angle/2)
        
        t.color(color1, color2)
        r = radius_mult * scale + random.uniform(-10, 10) * scale
        t.pensize(1)
        
        t.pendown()
        t.begin_fill()
        t.circle(r, angle)
        t.left(180 - angle)
        t.circle(r, angle)
        t.end_fill()

def draw_sunflower(x, y, scale):
    """Menggambar satu tangkai bunga matahari lengkap"""
    # 1. Daun di sekitar tangkai
    draw_leaf(x - 10, y - 80 * scale, 150, scale)
    draw_leaf(x + 10, y - 130 * scale, 30, scale)
    draw_leaf(x - 5, y - 200 * scale, 170, scale)

    # 2. Tangkai (Batang Bunga) yang sedikit berkelok
    t.penup()
    t.goto(x, y)
    t.setheading(270 + random.randint(-5, 5))
    t.pensize(int(18 * scale))
    t.color("#354E20")
    t.pendown()
    for _ in range(30):
        t.forward(15 * scale)
        t.right(random.uniform(-1.5, 1.5))
        
    # 3. Kelopak Bunga (Berlapis-lapis untuk efek bervolume/mekar)
    num_petals = 45
    # Lapisan belakang (Oranye kemerahan/gelap)
    draw_petal_layer(x, y, scale, num_petals, 140, 50, "#C65100", "#D97A00")
    # Lapisan tengah (Emas/Kuning pekat)
    draw_petal_layer(x, y, scale, num_petals, 120, 55, "#E08E00", "#FFB700", offset=180/num_petals)
    # Lapisan depan (Kuning terang)
    draw_petal_layer(x, y, scale, int(num_petals*0.8), 95, 60, "#FFC800", "#FFD700", offset=random.uniform(0, 15))

    # 4. Pusat Bunga Matahari (Biji) menggunakan Fibonacci Spiral
    num_seeds = int(400 * (scale ** 2))
    c = 3.5 * scale
    for i in range(num_seeds):
        # 137.508 adalah Sudut Emas (Golden Angle) untuk pola alam yang sempurna
        angle = i * 137.508 * math.pi / 180
        r = c * math.sqrt(i)
        seed_x = x + r * math.cos(angle)
        seed_y = y + r * math.sin(angle)
        
        t.penup()
        t.goto(seed_x, seed_y)
        t.pendown()
        
        # Warna biji memudar menjadi lebih terang di bagian luar
        dist = math.sqrt((seed_x-x)**2 + (seed_y-y)**2)
        max_dist = c * math.sqrt(num_seeds)
        
        if dist > max_dist * 0.8:
            t.color("#7A3E10") 
            t.dot(int(5 * scale))
        elif dist > max_dist * 0.6:
            t.color("#5E2C08")
            t.dot(int(4.5 * scale))
        elif dist > max_dist * 0.3:
            t.color("#351904")
            t.dot(int(4 * scale))
        else:
            t.color("#1A0C02")
            t.dot(int(3.5 * scale))

# --- MEMULAI LUKISAN ---

# Gambar latar belakang terlebih dahulu
draw_background()
screen.update()

# Gambar Bunga Matahari dengan ukuran dan posisi berbeda (dari belakang ke depan)
draw_sunflower(-250, 150, 0.6) # Kiri atas (Kecil)
draw_sunflower(250, -100, 0.8) # Kanan bawah (Sedang)
draw_sunflower(-150, -150, 1.0) # Kiri bawah
draw_sunflower(80, 120, 1.4)    # Utama (Sangat besar di tengah/kanan)

# Menambahkan tanda tangan di kanvas
t.penup()
t.goto(0, -370)
t.color("#FFD700")
t.write("Generative Sunflower Art", align="center", font=("Georgia", 18, "italic"))

screen.update()
turtle.done()
