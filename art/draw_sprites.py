"""Draw transparent 32-pixel tier attachments and the original package icon."""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
INK = "#211b23"
WOOD = "#724734"
WOOD_LIGHT = "#b47a51"
IRON = "#545461"
IRON_LIGHT = "#96969f"
STEEL_EDGE = "#b9b6b3"
BRASS = "#bf894c"
SLATE = "#394d5a"
SLATE_LIGHT = "#627c86"
RIM_TOP = "#959398"
RIM_FRONT = "#5b5765"


def site_attachment(site, level, lit=False):
    image = Image.new("RGBA", (32, 32))
    d = ImageDraw.Draw(image)
    signal = {
        "Stone": "#e7c481" if lit else "#bd9147",
        "Gold": "#ffe188" if lit else "#d59643",
        "Ooze": "#cfef86" if lit else "#8db058",
    }[site]

    def box(x0, y0, x1, y1, color):
        d.rectangle((x0, y0, x1, y1), fill=color)

    def poly(points, color):
        d.polygon(points, fill=color)

    def line(points, color, width=1):
        d.line(points, fill=color, width=width)

    def block(left, right, front, bottom, top_color, front_color, depth=2):
        # The front edge is horizontal. Depth projects toward the upper screen.
        box(left, front, right, bottom, INK)
        box(left + 1, front + 1, right - 1, bottom - 1, front_color)
        poly([(left, front), (left + 1, front - depth),
              (right - 1, front - depth), (right, front)], INK)
        line([(left + 1, front - 1), (right - 1, front - 1)], top_color)

    def lamp(x, front, mount):
        block(x, x + 4, front, front + 4, STEEL_EDGE, mount)
        box(x + 1, front + 1, x + 3, front + 2, signal)
        if lit:
            d.point((x + 1, front + 1), fill="#fff0ac" if site != "Ooze" else "#e8ffb4")

    if site == "Ooze":
        # Low corner blocks wrap around the basin, with caps above the front plates.
        for x, foot in ((3, 5), (24, 21)):
            block(x, x + 4, 20, 26, STEEL_EDGE, IRON)
            block(foot, foot + 6, 25, 28, IRON_LIGHT, IRON)
            d.point((x + 2, 22), fill=BRASS)
        if level >= 3:
            # The right-side pump has an oval lid, a curved body and a low outlet.
            box(24, 11, 31, 23, INK)
            box(25, 12, 30, 22, SLATE)
            box(26, 13, 27, 21, SLATE_LIGHT)
            d.ellipse((24, 8, 31, 13), fill=INK)
            d.ellipse((25, 9, 30, 12), fill=IRON_LIGHT)
            line([(26, 10), (28, 10)], STEEL_EDGE)
            line([(24, 16), (31, 16)], INK)
            line([(25, 17), (30, 17)], IRON_LIGHT)
            box(26, 14, 28, 15, signal)
            line([(26, 23), (26, 24), (23, 24), (23, 22)], INK, width=3)
            line([(26, 23), (26, 24), (23, 24)], STEEL_EDGE)
        if level == 4:
            # The light upper lip surrounds the existing water. The darker face drops forward.
            poly([(2, 17), (7, 17), (7, 25), (23, 25), (24, 19),
                  (29, 19), (29, 28), (25, 31), (6, 31), (2, 28)], INK)
            poly([(3, 26), (7, 28), (24, 28), (28, 26), (28, 28),
                  (25, 30), (6, 30), (3, 28)], RIM_FRONT)
            poly([(3, 18), (6, 18), (6, 25), (9, 26), (22, 26),
                  (24, 25), (25, 20), (28, 20), (28, 26), (24, 28),
                  (7, 28), (3, 26)], RIM_TOP)
            line([(7, 27), (23, 27)], STEEL_EDGE)
            for x in (3, 23):
                block(x + 1, x + 3, 18, 25, IRON_LIGHT, IRON)
                lamp(x, 15, SLATE)
        return image

    # Keep the shaft, doorway, and every foreground pixel below the header clear.
    if level <= 3:
        block(8, 24, 8, 11, WOOD_LIGHT, WOOD)
        for x in (10, 22):
            box(x - 1, 8, x + 1, 10, IRON)
            d.point((x, 8), fill=STEEL_EDGE)

    if level == 3:
        # One compact hoist sits directly on the header beam, with an open gap below the drum.
        box(13, 4, 15, 8, INK)
        box(20, 4, 22, 8, INK)
        line([(14, 5), (14, 7)], IRON_LIGHT)
        line([(21, 5), (21, 7)], IRON)
        block(12, 22, 3, 6, STEEL_EDGE, IRON, depth=1)
        d.ellipse((18, 2, 23, 7), fill=INK)
        d.ellipse((19, 3, 22, 6), fill=BRASS)
        d.point((20, 4), fill=signal)

    if level == 4:
        # One broad canopy with a visible roof plane. Both lights sit inside its front edge.
        poly([(6, 8), (11, 1), (21, 1), (26, 8), (26, 12), (6, 12)], INK)
        poly([(8, 8), (12, 2), (20, 2), (24, 8)], SLATE)
        poly([(11, 4), (12, 2), (20, 2), (21, 4)], SLATE_LIGHT)
        line([(10, 6), (22, 6)], SLATE_LIGHT)
        line([(7, 9), (25, 9)], STEEL_EDGE)
        box(8, 10, 24, 11, WOOD)
        for x in (10, 21):
            box(x, 10, x + 1, 11, signal)
    return image


def main():
    for site in ("Stone", "Gold", "Ooze"):
        for level in range(2, 5):
            atlas = Image.new("RGBA", (64, 32))
            for frame in range(2):
                atlas.paste(site_attachment(site, level, lit=bool(frame)), (frame * 32, 0))
            atlas.save(ROOT / f"{site}{level}.png")

    icon = Image.new("RGB", (64, 64), INK)
    d = ImageDraw.Draw(icon)
    d.rounded_rectangle((3, 3, 60, 60), radius=8, fill="#302639", outline="#876550", width=2)
    d.polygon([(11, 48), (15, 25), (25, 15), (40, 15), (51, 27), (54, 48)],
              fill="#515265", outline="#17131d", width=2)
    d.rectangle((23, 26, 42, 48), fill="#191821")
    d.rectangle((18, 22, 46, 26), fill=WOOD_LIGHT, outline=WOOD)
    d.line([(24, 45), (19, 52), (47, 52), (40, 45)], fill=IRON_LIGHT, width=2)
    d.rectangle((44, 29, 47, 34), fill="#edc86a")
    icon.resize((256, 256), Image.Resampling.NEAREST).save(ROOT.parent / "thunderstore/icon.png")


if __name__ == "__main__":
    main()
