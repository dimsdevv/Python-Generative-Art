import turtle
import random
import colorsys

# Setup layar
screen = turtle.Screen()
screen.setup(width=1000, height=700)
screen.bgcolor("black")
screen.title("Aesthetic Interactive Particles (Klik layar!)")
screen.tracer(0, 0) 

particles = []

class Particle:
    def __init__(self, x, y, hue):
        self.x = x
        self.y = y
        self.vx = random.uniform(-6, 6)
        self.vy = random.uniform(-6, 6)
        self.radius = random.uniform(3, 8)
        self.hue = hue
        # Masa hidup partikel
        self.life = 1.0
        self.decay = random.uniform(0.015, 0.03)

    def update(self):
        # Pergerakan dan efek gravitasi / perlambatan
        self.x += self.vx
        self.y += self.vy
        self.vx *= 0.95
        self.vy *= 0.95
        self.vy -= 0.1 # Sedikit efek gravitasi ke bawah (opsional)
        
        self.radius -= 0.1
        self.life -= self.decay
        self.hue = (self.hue + 0.02) % 1.0

    def draw(self, t):
        if self.radius > 0 and self.life > 0:
            # Konversi warna
            rgb = colorsys.hsv_to_rgb(self.hue, 0.8, self.life)
            
            # Gambar titik/lingkaran
            t.penup()
            t.goto(self.x, self.y - self.radius)
            t.pendown()
            t.color(rgb)
            t.begin_fill()
            t.circle(self.radius)
            t.end_fill()

# Turtle khusus untuk menggambar agar lebih cepat
drawer = turtle.Turtle()
drawer.hideturtle()
drawer.speed(0)
drawer.width(0)

global_hue = 0.0

# Fungsi yang dipanggil saat mouse diklik
def spawn_particles(x, y):
    global global_hue
    # Munculkan banyak partikel sekaligus
    for _ in range(25):
        particles.append(Particle(x, y, global_hue))

screen.onscreenclick(spawn_particles)

def animate():
    global global_hue
    drawer.clear() # Hapus frame sebelumnya
    
    global_hue = (global_hue + 0.005) % 1.0
    
    # Update dan gambar semua partikel
    for p in particles[:]:
        p.update()
        if p.life <= 0 or p.radius <= 0:
            particles.remove(p)
        else:
            p.draw(drawer)
            
    screen.update() # Render frame
    
    # Loop animasi
    screen.ontimer(animate, 16) # ~60 FPS (1000ms / 60 = 16ms)

# Teks instruksi di awal
drawer.penup()
drawer.goto(0, 0)
drawer.color("white")
drawer.write("Klik dimana saja untuk memunculkan partikel!", align="center", font=("Arial", 16, "bold"))
screen.update()

# Mulai animasi setelah 2 detik
screen.ontimer(animate, 2000)

turtle.done()
