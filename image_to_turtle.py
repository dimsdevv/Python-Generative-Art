import turtle
from PIL import Image
import random
import os
import math

# 1. Buka Gambar Source
image_path = r"d:\love\sunflower.jpeg"
try:
    img = Image.open(image_path).convert('RGB')
except Exception as e:
    print("Gagal membuka gambar")
    exit()

# Batasi resolusi processing agar komputer tidak hang, 
# tapi tetap mempertahankan semua warna dan detail penting.
MAX_SIZE = 300
img.thumbnail((MAX_SIZE, MAX_SIZE), Image.Resampling.LANCZOS)
width, height = img.size
pixels = img.load()

# Skala pembesaran di kanvas Turtle
SCALE = 2.5

screen = turtle.Screen()
# Saya hilangkan margin +150 agar kanvasnya full-frame tanpa pinggiran berlebih!
screen.setup(width=int(width*SCALE), height=int(height*SCALE))
screen.bgcolor("#111111") # Latar belakang kanvas abu-abu sangat gelap
screen.title("Generative Impressionist Painting")

# Render setiap 200 goresan agar animasi terlihat cepat namun Anda masih 
# bisa menikmati proses "melukis"nya secara sinematik
screen.tracer(200, 0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

# Jumlah goresan kuas (semakin banyak semakin detail seperti lukisan padat)
NUM_STROKES = 35000

for i in range(NUM_STROKES):
    # Ambil piksel acak dari gambar asli
    x = random.randint(0, width - 1)
    y = random.randint(0, height - 1)
    
    r, g, b = pixels[x, y]
    
    # Transformasi posisi dari gambar asli ke koordinat kanvas Turtle
    screen_x = (x - width/2) * SCALE
    screen_y = (height/2 - y) * SCALE
    
    # Berikan sedikit efek "kasar" (noise) pada penempatan kuas agar lukisan organik
    screen_x += random.uniform(-4, 4)
    screen_y += random.uniform(-4, 4)
    
    t.penup()
    t.goto(screen_x, screen_y)
    
    # ----------------------------------------------------
    # LOGIKA KUAS (BRUSH DYNAMICS):
    # Seperti pelukis asli, kita mulai dari kuas besar untuk warna dasar (blocking),
    # dan berakhir dengan kuas kecil tipis untuk detail.
    # ----------------------------------------------------
    progress = i / NUM_STROKES
    
    if progress < 0.4:
        # Lapisan Dasar (Base Coat): Kuas tebal dan panjang
        t.pensize(random.randint(7, 14))
        brush_length = random.randint(20, 35)
    elif progress < 0.75:
        # Lapisan Tengah: Kuas sedang untuk membentuk objek
        t.pensize(random.randint(4, 8))
        brush_length = random.randint(10, 20)
    else:
        # Lapisan Detail (Highlight): Kuas kecil dan pendek untuk tekstur tajam
        t.pensize(random.randint(1, 3))
        brush_length = random.randint(4, 10)
        
    t.color('#%02x%02x%02x' % (r, g, b))
    t.pendown()
    
    # Arah kuas (Brush Direction):
    # Diambil dari tingkat kecerahan warna dan posisi (membuat efek "Flow" khas Van Gogh)
    brightness = (r + g + b) / 3
    angle = brightness + (math.sin(x*0.05) * math.cos(y*0.05) * 60) + random.uniform(-10, 10)
    t.setheading(angle)
    
    # Tipe Goresan: Lurus atau Melengkung
    if random.random() > 0.5:
        t.forward(brush_length)
    else:
        t.circle(brush_length * 2, random.randint(15, 35))

# Memaksa render sisa goresan di akhir
screen.update()
turtle.done()
