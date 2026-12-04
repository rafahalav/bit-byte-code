from pathlib import Path
import math
import random
from PIL import Image, ImageDraw, ImageFilter

WIDTH, HEIGHT = 1600, 900

OUTPUT = Path("assets/images/banners")
OUTPUT.mkdir(parents=True, exist_ok=True)

NAVY = (7, 19, 33)
DEEP_BLUE = (18, 35, 56)
BLUE = (37, 137, 255)
CYAN = (54, 197, 240)
SOFT_CYAN = (117, 221, 245)
VIOLET = (177, 140, 255)
GOLD = (221, 175, 69)
ORANGE = (255, 155, 84)


def background():
    image = Image.new("RGB", (WIDTH, HEIGHT))
    pixels = image.load()

    for y in range(HEIGHT):
        for x in range(WIDTH):
            glow = max(0, 1 - math.sqrt(
                ((x - 1120) / 1050) ** 2 +
                ((y - 420) / 850) ** 2
            ))

            blend = glow * 0.65
            pixels[x, y] = tuple(
                int(NAVY[i] * (1 - blend) +
                    DEEP_BLUE[i] * blend)
                for i in range(3)
            )

    return image


def glow_circle(layer, x, y, radius, color):
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    draw.ellipse(
        (x-radius, y-radius, x+radius, y+radius),
        fill=(*color, 90)
    )

    overlay = overlay.filter(ImageFilter.GaussianBlur(radius * 0.65))
    layer.alpha_composite(overlay)


def grid(draw):
    for x in range(0, WIDTH, 80):
        draw.line((x, 0, x, HEIGHT), fill=(30, 65, 91), width=1)

    for y in range(0, HEIGHT, 80):
        draw.line((0, y, WIDTH, y), fill=(30, 65, 91), width=1)


def neural_network(layer, seed=10, accent=CYAN):
    random.seed(seed)
    draw = ImageDraw.Draw(layer)

    points = []

    for _ in range(48):
        points.append((
            random.randint(650, 1510),
            random.randint(100, 800)
        ))

    for i, point in enumerate(points):
        distances = sorted(
            points[:i] + points[i+1:],
            key=lambda p: math.dist(point, p)
        )

        for other in distances[:3]:
            if math.dist(point, other) < 260:
                draw.line(
                    (*point, *other),
                    fill=(*accent, 65),
                    width=2
                )

    for x, y in points:
        glow_circle(layer, x, y, 15, accent)
        draw.ellipse(
            (x-5, y-5, x+5, y+5),
            fill=(*accent, 230)
        )


def circuit_pattern(draw, color=BLUE):
    for i in range(14):
        y = 100 + i * 55
        start = 720 + (i % 4) * 35
        end = random.randint(1250, 1570)

        draw.line(
            [(start, y), (end-70, y), (end, y+35)],
            fill=(*color, 115),
            width=3
        )

        draw.ellipse(
            (end-7, y+28, end+7, y+42),
            fill=(*color, 200)
        )


def processor(layer):
    draw = ImageDraw.Draw(layer)

    cx, cy = 1160, 450

    for size, color, width in [
        (360, BLUE, 3),
        (290, CYAN, 2),
        (210, SOFT_CYAN, 2),
    ]:
        draw.rounded_rectangle(
            (cx-size//2, cy-size//2,
             cx+size//2, cy+size//2),
            radius=24,
            outline=(*color, 180),
            width=width
        )

    glow_circle(layer, cx, cy, 115, BLUE)

    draw.rounded_rectangle(
        (cx-75, cy-75, cx+75, cy+75),
        radius=18,
        outline=(*CYAN, 240),
        fill=(10, 35, 58, 230),
        width=5
    )

    for offset in range(-120, 121, 40):
        draw.line(
            (cx+offset, cy-180, cx+offset, cy-145),
            fill=(*CYAN, 180), width=4
        )
        draw.line(
            (cx+offset, cy+145, cx+offset, cy+180),
            fill=(*CYAN, 180), width=4
        )


def make_banner(name, theme):
    image = background().convert("RGBA")
    glow_circle(image, 1150, 440, 390, theme["accent"])

    draw = ImageDraw.Draw(image)
    grid(draw)

    if theme["type"] == "ai":
        neural_network(image, 21, CYAN)
        processor(image)

        neural_network(image, 44, VIOLET)

    elif theme["type"] == "software":
        circuit_pattern(draw, BLUE)

        # Representação abstrata de código
        for i in range(8):
            x = 780 + i * 55
            y = 180 + (i % 3) * 150

            draw.rounded_rectangle(
                (x, y, x+230, y+100),
                radius=8,
                outline=(*CYAN, 140),
                width=2
            )

            for line in range(3):
                length = random.randint(45, 170)
                draw.line(
                    (x+20, y+25+line*22,
                     x+20+length, y+25+line*22),
                    fill=(*BLUE, 180),
                    width=4
                )

    elif theme["type"] == "linux":
        # Terminais e arquitetura de software livre
        panels = [
            (790, 180, 1380, 430),
            (930, 490, 1510, 720)
        ]

        for x1, y1, x2, y2 in panels:
            glow_circle(image, x1 + 180, y1 + 100, 100, CYAN)
            draw.rounded_rectangle(
                (x1, y1, x2, y2),
                radius=18,
                outline=(*CYAN, 190),
                fill=(7, 19, 33, 185),
                width=3
            )
            draw.line(
                (x1, y1 + 42, x2, y1 + 42),
                fill=(*BLUE, 180),
                width=2
            )

        # Linhas de terminal
        for i in range(5):
            y = 250 + i * 32
            draw.text((825, y), ">_", fill=(*SOFT_CYAN, 240))
            draw.line(
                (880, y + 10, 880 + random.randint(100, 350), y + 10),
                fill=(*CYAN, 190),
                width=4
            )

        # Conexões entre sistemas
        nodes = [(850, 600), (1080, 550), (1280, 640), (1450, 550)]
        for a, b in zip(nodes, nodes[1:]):
            draw.line((*a, *b), fill=(*BLUE, 190), width=4)

        for x, y in nodes:
            glow_circle(image, x, y, 24, CYAN)
            draw.ellipse(
                (x-9, y-9, x+9, y+9),
                fill=(*SOFT_CYAN, 245)
            )

    elif theme["type"] == "security":
        # Escudo digital e elementos de análise
        cx, cy = 1160, 430
        shield = [
            (cx, cy-230),
            (cx+175, cy-155),
            (cx+145, cy+75),
            (cx, cy+225),
            (cx-145, cy+75),
            (cx-175, cy-155),
            (cx, cy-230)
        ]

        glow_circle(image, cx, cy, 250, BLUE)
        draw.line(shield, fill=(*CYAN, 230), width=8, joint="curve")

        inner = [
            (cx, cy-145),
            (cx+105, cy-100),
            (cx+85, cy+55),
            (cx, cy+145),
            (cx-85, cy+55),
            (cx-105, cy-100),
            (cx, cy-145)
        ]
        draw.line(inner, fill=(*SOFT_CYAN, 200), width=4, joint="curve")

        # Cadeado central
        draw.rounded_rectangle(
            (cx-55, cy-25, cx+55, cy+65),
            radius=12,
            fill=(10, 35, 58, 230),
            outline=(*CYAN, 240),
            width=5
        )
        draw.arc(
            (cx-35, cy-75, cx+35, cy+5),
            180, 360,
            fill=(*SOFT_CYAN, 240),
            width=8
        )
        draw.ellipse(
            (cx-7, cy+5, cx+7, cy+19),
            fill=(*GOLD, 245)
        )
        draw.line(
            (cx, cy+17, cx, cy+42),
            fill=(*GOLD, 245),
            width=5
        )

        # Linhas de análise e conexões laterais
        for i in range(6):
            y = 180 + i * 95
            x1 = 760 + (i % 2) * 45
            draw.line(
                (x1, y, x1 + 170, y),
                fill=(*BLUE, 170),
                width=3
            )
            draw.ellipse(
                (x1+165, y-6, x1+177, y+6),
                fill=(*CYAN, 230)
            )

    elif theme["type"] == "engineering":
        circuit_pattern(draw, SOFT_CYAN)
        neural_network(image, 89, BLUE)

        # Nós e conexões de infraestrutura
        nodes = [
            (850, 230), (1120, 170), (1400, 300),
            (930, 570), (1260, 680), (1510, 570)
        ]

        for a, b in zip(nodes, nodes[1:]):
            draw.line(
                (*a, *b),
                fill=(*CYAN, 170),
                width=5
            )

        for x, y in nodes:
            glow_circle(image, x, y, 30, CYAN)
            draw.ellipse(
                (x-12, y-12, x+12, y+12),
                fill=(*SOFT_CYAN, 245)
            )

    # Faixa escura à esquerda para permitir texto sobreposto no site
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)

    for x in range(900):
        alpha = int(155 * (1 - x / 900))
        odraw.line(
            (x, 0, x, HEIGHT),
            fill=(7, 19, 33, alpha)
        )

    image.alpha_composite(overlay)

    # Acabamento
    image = image.convert("RGB")
    image = image.filter(ImageFilter.UnsharpMask(
        radius=2, percent=115, threshold=3
    ))

    destination = OUTPUT / name
    image.save(destination, "PNG", optimize=True)

    print(f"Gerado: {destination}")


def main():
    themes = [
        (
            "linux-banner.png",
            {"type": "linux", "accent": CYAN}
        ),
        (
            "security-banner.png",
            {"type": "security", "accent": BLUE}
        ),
    ]

    for name, theme in themes:
        make_banner(name, theme)

    print("\nDois novos banners PNG criados com sucesso.")
    print(f"Dimensão: {WIDTH} x {HEIGHT}")
    print(f"Diretório: {OUTPUT}")


if __name__ == "__main__":
    main()
