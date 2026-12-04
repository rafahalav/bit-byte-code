from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
from datetime import datetime
import math
import shutil

W, H = 1800, 700

output = Path("assets/images/banners/laboratory-background.png")
static = Path("static/images/banners/laboratory-background.png")

output.parent.mkdir(parents=True, exist_ok=True)
static.parent.mkdir(parents=True, exist_ok=True)

# Backup da imagem anterior
if output.exists():
    backup = output.with_name(
        f"laboratory-background.backup-{datetime.now():%Y%m%d-%H%M%S}.png"
    )
    shutil.copy2(output, backup)
    print(f"Backup: {backup}")

# Fundo
img = Image.new("RGB", (W, H), "#071321")
draw = ImageDraw.Draw(img)

# Luz ambiente discreta
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)

gd.ellipse((1000, 50, 1760, 750), fill=(37, 137, 255, 34))
gd.ellipse((1130, 100, 1630, 620), fill=(54, 197, 240, 22))

glow = glow.filter(ImageFilter.GaussianBlur(100))
img = Image.alpha_composite(img.convert("RGBA"), glow)

# Cérebro frontal: dois hemisférios com contorno lobulado
brain = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(brain)

cx, cy = 1320, 345

# Silhueta dos dois hemisférios
for side in (-1, 1):
    hemisphere = []

    for i in range(181):
        angle = math.radians(-90 + i)
        lobe = (
            1
            + 0.045 * math.sin(angle * 9)
            + 0.025 * math.sin(angle * 15)
        )

        x = cx + side * (155 * lobe * math.cos(angle))
        y = cy + 220 * lobe * math.sin(angle)

        hemisphere.append((int(x), int(y)))

    d.polygon(
        hemisphere + [(cx, cy + 205), (cx, cy - 215)],
        fill=(15, 48, 72, 205)
    )

    d.line(
        hemisphere,
        fill=(54, 197, 240, 190),
        width=4,
        joint="curve"
    )

# Base inferior do cérebro
d.arc(
    (cx - 155, cy + 105, cx + 155, cy + 270),
    start=5, end=175,
    fill=(54, 197, 240, 130),
    width=3
)

# Fissura longitudinal central
d.line(
    [
        (cx, cy - 205),
        (cx - 7, cy - 130),
        (cx + 5, cy - 55),
        (cx - 5, cy + 30),
        (cx + 6, cy + 110),
        (cx, cy + 205)
    ],
    fill=(117, 221, 245, 210),
    width=4
)

# Sulcos cerebrais curvos em cada hemisfério
for side in (-1, 1):
    for index in range(5):
        y = cy - 145 + index * 65

        points = []
        for step in range(45):
            t = step / 44

            x = (
                cx + side * (25 + index * 5)
                + side * (105 * t)
            )

            yy = (
                y
                + 19 * math.sin(t * math.pi * 2 + index * .8)
                + 10 * math.sin(t * math.pi * 4)
            )

            points.append((int(x), int(yy)))

        d.line(
            points,
            fill=(117, 221, 245, 100),
            width=3
        )

# Pequenos nós luminosos nas conexões
for side in (-1, 1):
    for index in range(8):
        x = cx + side * (55 + (index % 3) * 35)
        y = cy - 125 + index * 34

        d.ellipse(
            (x-3, y-3, x+3, y+3),
            fill=(54, 197, 240, 210)
        )

# Circuitos discretos ao redor do cérebro
for i in range(8):
    y = 100 + i * 70

    d.line(
        [
            (1550, y),
            (1600, y),
            (1630, y + 20),
            (1730, y + 20)
        ],
        fill=(37, 137, 255, 90),
        width=2
    )

    d.ellipse(
        (1726, y + 16, 1734, y + 24),
        fill=(54, 197, 240, 170)
    )

# Brilho suave do desenho
blurred = brain.filter(ImageFilter.GaussianBlur(13))
img = Image.alpha_composite(img, blurred)
img = Image.alpha_composite(img, brain)

# Escurecimento suave à esquerda para leitura do texto
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)

for x in range(W):
    alpha = int(180 * max(0, 1 - x / 1150))
    od.line((x, 0, x, H), fill=(7, 19, 33, alpha))

img = Image.alpha_composite(img, overlay)

# Exportação
img.convert("RGB").save(output, optimize=True)
shutil.copy2(output, static)

print("Nova imagem criada.")
print(f"Arquivo: {output}")
print(f"Dimensões: {W} x {H}")
print(f"Arquivo publicado: {static}")
