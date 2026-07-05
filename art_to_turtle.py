import turtle
from PIL import Image
import random
import os
import math

image_path = r"d:\love\art.jpg"
if not os.path.exists(image_path):
    print(f"Gagal membuka gambar. File tidak ditemukan di {image_path}")
    exit()

# 1. Resolusi Ekstra Tinggi
# Ditingkatkan menjadi 500 agar detail sekecil apapun dari gambar asli dapat ditangkap.
MAX_SIZE = 500
img = Image.open(image_path).convert('RGB')
img.thumbnail((MAX_SIZE, MAX_SIZE), Image.Resampling.LANCZOS)
width, height = img.size
pixels = img.load()

SCALE = 1.6 # Skala tampilan layar

screen = turtle.Screen()
screen.setup(width=int(width*SCALE), height=int(height*SCALE))
screen.bgcolor("#050505")
screen.title("Adaptive 3D Wet Oil Painting (Advanced AI Edge Detection)")

# Tracer diperbesar agar proses rendering jauh lebih cepat
screen.tracer(1500, 0) 

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

def clamp(v):
    return max(0, min(255, int(v)))

# Fungsi Kecerdasan Buatan (AI) Sederhana: Deteksi Tepi (Edge Detection)
def get_brightness(x, y):
    if x >= width or y >= height: return 0
    r, g, b = pixels[x, y]
    return (r + g + b) / 3

def get_gradient(x, y):
    """Menghitung seberapa kontras pixel ini dengan sekitarnya. 
       Jika kontras tinggi, berarti ini adalah TEPI/DETAIL PENTING."""
    if x >= width - 1 or y >= height - 1:
        return 0
    b_center = get_brightness(x, y)
    b_right = get_brightness(x+1, y)
    b_down = get_brightness(x, y+1)
    return abs(b_center - b_right) + abs(b_center - b_down)

# Modul Goresan 3D Tingkat Lanjut (Cat Minyak Basah)
def draw_3d_wet_stroke(x, y, size, length, angle, is_detail=False):
    r, g, b = pixels[x, y]
    screen_x = (x - width/2) * SCALE + random.uniform(-1, 1)
    screen_y = (height/2 - y) * SCALE + random.uniform(-1, 1)
    
    # LAYER 1: Bayangan (Deep Shadow)
    # Memberi kedalaman ekstra agar cat terlihat timbul dan bervolume
    t.penup()
    t.goto(screen_x + size*0.3, screen_y - size*0.3)
    t.setheading(angle)
    t.color('#%02x%02x%02x' % (clamp(r*0.4), clamp(g*0.4), clamp(b*0.4)))
    t.pensize(size)
    t.pendown()
    t.forward(length)
    
    # LAYER 2: Warna Utama (Thick Pigment)
    t.penup()
    t.goto(screen_x, screen_y)
    t.setheading(angle)
    t.color('#%02x%02x%02x' % (r, g, b))
    t.pensize(size * 0.8 if size > 1 else 1)
    t.pendown()
    t.forward(length)
    
    # LAYER 3: Wet Gloss Highlight (Pantulan Cahaya Cat Basah)
    # Highlight dibuat mendekati putih/terang seperti pantulan lampu pada cat minyak yang belum kering
    if size >= 3:
        t.penup()
        t.goto(screen_x - size*0.15, screen_y + size*0.15)
        t.setheading(angle)
        hr = clamp(r + (255-r)*0.65)
        hg = clamp(g + (255-g)*0.65)
        hb = clamp(b + (255-b)*0.65)
        t.color('#%02x%02x%02x' % (hr, hg, hb))
        t.pensize(size * 0.2 if is_detail else size * 0.3)
        t.pendown()
        t.forward(length * 0.8)

# =========================================================================
# FASE 1: BASE COAT (Mewarnai Latar Belakang / Area Datar Secara Kilat)
# Menggunakan kuas raksasa melompati banyak piksel sekaligus.
# =========================================================================
for y in range(0, height, 9):
    for x in range(0, width, 9):
        # Tambahkan sedikit acakan agar tidak terlihat kotak-kotak
        rx = min(width-1, x + random.randint(-3, 3))
        ry = min(height-1, y + random.randint(-3, 3))
        angle = get_brightness(rx, ry) + random.randint(-15, 15)
        draw_3d_wet_stroke(rx, ry, size=16, length=35, angle=angle)

screen.update()

# =========================================================================
# FASE 2: MID-TONE DETAILS (Membentuk Objek)
# Memindai area dengan perbedaan warna sedang.
# =========================================================================
for y in range(0, height, 4):
    for x in range(0, width, 4):
        if get_gradient(x, y) > 8: # Hanya lukis jika area ini mulai memiliki detail
            rx = min(width-1, x + random.randint(-1, 1))
            ry = min(height-1, y + random.randint(-1, 1))
            angle = get_brightness(rx, ry) + 45
            draw_3d_wet_stroke(rx, ry, size=7, length=15, angle=angle)

screen.update()

# =========================================================================
# FASE 3: SHARP DETAILS & EDGES (Penyempurnaan Tepi Super Tajam)
# Menggunakan Kuas 3D Mikroskopis HANYA pada bagian gambar yang paling tajam/penting.
# =========================================================================
for y in range(0, height, 1):
    for x in range(0, width, 1):
        if get_gradient(x, y) > 22: # Hanya lukis di TEPIAN yang sangat kontras
            angle = get_brightness(x, y) + 90
            draw_3d_wet_stroke(x, y, size=2, length=6, angle=angle, is_detail=True)

# Selesai
screen.update()
t.penup()
t.goto(0, -(height*SCALE)/2 + 20)
t.color("white")
t.write("Masterpiece Adaptive Selesai!", align="center", font=("Georgia", 16, "bold"))
screen.update()

turtle.done()
