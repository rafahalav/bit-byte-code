from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import math
import random

# ==========================================================
# BIT BYTE CODE — PUBLICATIONS BACKGROUND
# C / GCC / MAKEFILE / LINUX
# ==========================================================

WIDTH, HEIGHT = 1800, 700
OUTPUT = Path("assets/images/banners/publications-background.png")

random.seed(42)

# Paleta oficial do projeto
BG = (7, 19, 33)
NAVY = (18, 35, 56)
BLUE = (37, 137, 255)
CYAN = (54, 197, 240)
SOFT_CYAN = (117, 221, 245)
AMBER = (241, 199, 91)
ORANGE = (255, 155, 84)
STEEL = (154, 175, 195)
WHITE = (234, 241, 248)

# ----------------------------------------------------------
# Fundo em gradiente
# ----------------------------------------------------------

img = Image.new("RGB", (WIDTH, HEIGHT))
pixels = img.load()

for y in range(HEIGHT):
    for x in range(WIDTH):
        vertical = y / HEIGHT
        horizontal = x / WIDTH

        base = (
            int(BG[0] + vertical * 3),
            int(BG[1] + vertical * 8),
            int(BG[2] + vertical * 13),
        )

        glow = max(0, 1 - math.sqrt(
            ((x - 1450) / 850) ** 2 +
            ((y - 320) / 500) ** 2
        ))

        pixels[x, y] = (
            min(255, int(base[0] + glow * 5)),
            min(255, int(base[1] + glow * 35)),
            min(255, int(base[2] + glow * 65)),
        )

draw = ImageDraw.Draw(img, "RGBA")

# ----------------------------------------------------------
# Grade técnica discreta
# ----------------------------------------------------------

for x in range(0, WIDTH, 50):
    draw.line((x, 0, x, HEIGHT), fill=(54, 197, 240, 12), width=1)

for y in range(0, HEIGHT, 50):
    draw.line((0, y, WIDTH, y), fill=(54, 197, 240, 12), width=1)

# ----------------------------------------------------------
# Pontos luminosos e linhas de circuito
# ----------------------------------------------------------

for _ in range(75):
    x = random.randint(650, WIDTH - 30)
    y = random.randint(20, HEIGHT - 20)
    r = random.choice([1, 2, 3])

    draw.ellipse(
        (x-r, y-r, x+r, y+r),
        fill=(54, 197, 240, random.randint(35, 100))
    )

for i in range(12):
    x = random.randint(850, 1750)
    y = random.randint(30, 650)
    length = random.randint(50, 180)

    draw.line(
        (x, y, x + length, y),
        fill=(37, 137, 255, 55),
        width=2
    )
    draw.line(
        (x + length, y, x + length, y + 35),
        fill=(54, 197, 240, 45),
        width=2
    )

# ----------------------------------------------------------
# Fontes
# ----------------------------------------------------------

def load_font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
        if bold else
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",

        "/usr/share/fonts/truetype/liberation2/LiberationMono-Bold.ttf"
        if bold else
        "/usr/share/fonts/truetype/liberation2/LiberationMono-Regular.ttf",
    ]

    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)

    return ImageFont.load_default()

font_small = load_font(15)
font_code = load_font(17)
font_header = load_font(15, True)
font_label = load_font(19, True)
font_big = load_font(34, True)

# ----------------------------------------------------------
# Painel de código C — lado direito
# ----------------------------------------------------------

panel = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
pd = ImageDraw.Draw(panel, "RGBA")

# Janela principal
pd.rounded_rectangle(
    (930, 65, 1690, 445),
    radius=12,
    fill=(9, 25, 42, 225),
    outline=(54, 197, 240, 75),
    width=2
)

# Barra superior
pd.rounded_rectangle(
    (930, 65, 1690, 110),
    radius=12,
    fill=(18, 35, 56, 240)
)
pd.rectangle((930, 94, 1690, 110), fill=(18, 35, 56, 240))

# Indicadores da janela
for i, color in enumerate([
    (255, 155, 84, 220),
    (241, 199, 91, 220),
    (54, 197, 240, 220)
]):
    x = 953 + i * 22
    pd.ellipse((x, 82, x+9, 91), fill=color)

pd.text(
    (1030, 79),
    "main.c  |  C SOURCE",
    font=font_header,
    fill=(154, 175, 195, 230)
)

# Código
code = [
    ("#include", CYAN),
    (" <stdio.h>", WHITE),
    ("", WHITE),
    ("struct Build {", AMBER),
    ("    int modules;", WHITE),
    ("    char *compiler;", WHITE),
    ("};", AMBER),
    ("", WHITE),
    ("int main(void) {", SOFT_CYAN),
    ('    printf("Building...");', WHITE),
    ("    return 0;", WHITE),
    ("}", SOFT_CYAN),
]

y = 130

for line, color in code:
    pd.text((970, y), line, font=font_code, fill=(*color, 230))
    y += 25

# Número de linhas
for i in range(len(code)):
    pd.text(
        (950, 130 + i * 25),
        f"{i+1:02}",
        font=font_small,
        fill=(113, 134, 156, 130)
    )

img = Image.alpha_composite(img.convert("RGBA"), panel)

# ----------------------------------------------------------
# Painel de terminal GCC
# ----------------------------------------------------------

terminal = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
td = ImageDraw.Draw(terminal, "RGBA")

td.rounded_rectangle(
    (1050, 480, 1690, 650),
    radius=10,
    fill=(5, 16, 29, 235),
    outline=(37, 137, 255, 90),
    width=2
)

td.text(
    (1080, 498),
    "LINUX TERMINAL  /  GCC BUILD",
    font=font_header,
    fill=CYAN
)

terminal_lines = [
    ("$ gcc -Wall -Wextra main.c -o app", SOFT_CYAN),
    ("$ make all", AMBER),
    ("[CC] main.c  -> main.o", WHITE),
    ("[LD] main.o  -> app", WHITE),
    ("[OK] Build completed successfully", (117, 221, 245)),
]

y = 530

for line, color in terminal_lines:
    td.text((1080, y), line, font=font_small, fill=(*color, 235))
    y += 22

img = Image.alpha_composite(img, terminal)

# ----------------------------------------------------------
# Diagrama de compilação
# ----------------------------------------------------------

diagram = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
dd = ImageDraw.Draw(diagram, "RGBA")

nodes = [
    (730, 535, "SOURCE", BLUE),
    (850, 535, "GCC", CYAN),
    (970, 535, "OBJECT", AMBER),
]

for i in range(len(nodes) - 1):
    x1 = nodes[i][0] + 85
    x2 = nodes[i+1][0]
    y = 565

    dd.line((x1, y, x2, y), fill=(54, 197, 240, 150), width=3)
    dd.polygon(
        [(x2-8, y-5), (x2, y), (x2-8, y+5)],
        fill=(54, 197, 240, 180)
    )

for x, y, label, color in nodes:
    dd.rounded_rectangle(
        (x, y, x+85, y+48),
        radius=7,
        fill=(18, 35, 56, 220),
        outline=(*color, 180),
        width=2
    )
    dd.text(
        (x+9, y+16),
        label,
        font=load_font(11, True),
        fill=(*color, 255)
    )

img = Image.alpha_composite(img, diagram)

# ----------------------------------------------------------
# MAKEFILE — detalhe visual
# ----------------------------------------------------------

makefile = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
md = ImageDraw.Draw(makefile, "RGBA")

md.rounded_rectangle(
    (650, 80, 890, 260),
    radius=9,
    fill=(12, 29, 47, 205),
    outline=(241, 199, 91, 80),
    width=2
)

md.text(
    (675, 98),
    "Makefile",
    font=font_label,
    fill=AMBER
)

make_lines = [
    ("CC = gcc", CYAN),
    ("CFLAGS = -Wall", WHITE),
    ("", WHITE),
    ("all: app", AMBER),
    ("app: main.o", WHITE),
    ("    $(CC) $^ -o $@", WHITE),
]

y = 140

for line, color in make_lines:
    md.text((675, y), line, font=font_small, fill=(*color, 230))
    y += 21

img = Image.alpha_composite(img, makefile)

# ----------------------------------------------------------
# Brilho sutil nas áreas técnicas
# ----------------------------------------------------------

glow = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)

gd.ellipse(
    (1000, 120, 1800, 700),
    fill=(37, 137, 255, 25)
)

glow = glow.filter(ImageFilter.GaussianBlur(90))
img = Image.alpha_composite(img, glow)

# ----------------------------------------------------------
# Vinheta para preservar legibilidade do conteúdo
# ----------------------------------------------------------

overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)

for x in range(WIDTH):
    alpha = int(65 * (1 - x / WIDTH) ** 2)
    od.line((x, 0, x, HEIGHT), fill=(7, 19, 33, alpha))

img = Image.alpha_composite(img, overlay)

# ----------------------------------------------------------
# Exportação
# ----------------------------------------------------------

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

img.convert("RGB").save(
    OUTPUT,
    format="PNG",
    optimize=True
)

print()
print("==============================================")
print(" BANNER DE PUBLICAÇÕES CRIADO")
print("==============================================")
print(f"Arquivo: {OUTPUT}")
print(f"Dimensões: {WIDTH} x {HEIGHT}")
print(f"Tamanho: {OUTPUT.stat().st_size / 1024:.1f} KB")
print("==============================================")
