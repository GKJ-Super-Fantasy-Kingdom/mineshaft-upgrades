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

    def line(points, color, width=1):
        d.line(points, fill=color, width=width)

    def lamp(x, y, mount):
        box(x, y, x + 4, y + 5, INK)
        box(x + 1, y + 1, x + 3, y + 3, mount)
        box(x + 1, y + 2, x + 2, y + 3, signal)
        d.point((x + 1, y + 2), fill="#fff0ac" if lit else signal)

    if site == "Ooze":
        # Edge brackets and fittings leave the pool and its wheel visible.
        for x, foot in ((4, 7), (24, 22)):
            box(x, 17, x + 3, 26, INK)
            box(x + 1, 18, x + 2, 24, IRON)
            line([(x + 1, 18), (x + 1, 22)], STEEL_EDGE)
            box(foot, 24, foot + 2, 26, IRON_LIGHT)
            d.point((x + 2, 23), fill=BRASS)
        if level >= 3:
            # A tall elbow with a brass valve reads as one shape at world scale.
            elbow = [(24, 25), (28, 25), (28, 13), (26, 13), (26, 10)]
            line(elbow, INK, width=5)
            line(elbow, IRON_LIGHT, width=3)
            line([(27, 22), (27, 15)], STEEL_EDGE)
            box(24, 8, 28, 10, INK)
            box(25, 9, 27, 9, BRASS)
            box(27, 15, 30, 17, INK)
            box(28, 15, 29, 16, signal)
        if level == 4:
            # Only the outer rim grows. The native basin and wheel remain open.
            d.polygon([(3, 23), (7, 23), (7, 26), (24, 26),
                       (24, 23), (29, 23), (29, 28), (26, 30),
                       (6, 30), (3, 28)], fill=INK)
            line([(4, 25), (6, 25), (6, 27), (25, 27), (25, 25), (28, 25)],
                 IRON_LIGHT, width=2)
            line([(8, 28), (23, 28)], IRON)
            for x in (3, 24):
                box(x + 1, 15, x + 2, 23, INK)
                lamp(x, 11, IRON_LIGHT)
        return image

    # Broader straps frame the timber and doorway without covering the sign.
    for x in (8, 22):
        box(x, 8, x + 2, 19, INK)
        box(x + 1, 9, x + 1, 17, IRON_LIGHT)
        line([(x + 1, 10), (x + 1, 12)], STEEL_EDGE)
        d.point((x + 1, 15), fill=BRASS)
        box(x - 1, 18, x + 2, 19, IRON)

    if level >= 3:
        # A round, raised hoist changes the outline above one side of the shaft.
        box(20, 4, 22, 9, INK)
        line([(21, 5), (21, 8)], WOOD_LIGHT)
        d.ellipse((20, 1, 27, 8), fill=INK)
        d.ellipse((21, 2, 26, 7), fill=BRASS)
        d.ellipse((22, 3, 25, 6), fill=IRON)
        box(23, 4, 24, 5, signal)
        line([(26, 7), (26, 13), (25, 13)], INK)
        d.point((26, 11), fill=STEEL_EDGE)

    if level == 4:
        # The roof reads as a wide silhouette; the two lamps frame the entrance.
        d.polygon([(5, 8), (10, 3), (20, 3), (26, 7), (27, 9), (5, 9)], fill=INK)
        d.polygon([(7, 7), (11, 4), (19, 4), (24, 7)], fill=IRON)
        line([(7, 7), (11, 4), (19, 4), (24, 7)], STEEL_EDGE)
        line([(7, 8), (25, 8)], WOOD)
        d.point((15, 6), fill=BRASS)
        for x in (7, 22):
            lamp(x, 16, WOOD_LIGHT)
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
