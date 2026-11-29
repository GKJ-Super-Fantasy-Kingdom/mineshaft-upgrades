"""Draw transparent 32-pixel tier attachments and the original package icon."""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
INK = "#211b23"
WOOD = "#724734"
WOOD_LIGHT = "#b47a51"
IRON = "#545461"
IRON_LIGHT = "#96969f"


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

    def line(points, color):
        d.line(points, fill=color)

    if site == "Ooze":
        # Edge brackets and fittings leave the pool and its wheel visible.
        for x in (5, 24):
            box(x, 20, x + 2, 25, INK)
            box(x + 1, 21, x + 1, 24, IRON)
            d.point((x + 1, 22), fill=IRON_LIGHT)
        box(7, 25, 9, 26, IRON)
        box(22, 25, 24, 26, IRON)
        if level >= 3:
            line([(24, 24), (27, 24), (27, 20), (29, 20), (29, 16)], INK)
            line([(25, 25), (28, 25), (28, 21), (30, 21), (30, 17)], INK)
            line([(25, 24), (28, 24), (28, 20), (30, 20), (30, 17)], IRON_LIGHT)
            box(28, 15, 30, 16, IRON)
            d.point((29, 15), fill=signal)
        if level == 4:
            # A short stone rim and indicator lamps keep the center open.
            box(8, 26, 23, 28, INK)
            box(9, 26, 22, 27, IRON)
            line([(11, 26), (14, 26)], IRON_LIGHT)
            line([(18, 26), (21, 26)], IRON_LIGHT)
            box(4, 7, 7, 12, INK)
            box(5, 8, 6, 10, IRON)
            d.point((6, 9), fill=signal)
            box(25, 7, 28, 10, INK)
            box(26, 8, 27, 9, IRON)
            d.point((26, 8), fill=signal)
        return image

    # Clamp iron straps to the ends of the existing timber. The broad front,
    # black entrance, and surrounding mineral deposits remain recognizable.
    for x in (8, 22):
        box(x, 9, x + 1, 16, INK)
        line([(x, 10), (x, 15)], IRON)
        d.point((x, 11), fill=IRON_LIGHT)
        d.point((x, 14), fill=IRON_LIGHT)

    if level >= 3:
        # An offset pulley attaches to the upper edge of the old sign.
        box(18, 6, 20, 9, INK)
        line([(19, 7), (19, 9)], WOOD_LIGHT)
        box(19, 4, 22, 6, INK)
        box(20, 5, 22, 5, IRON_LIGHT)
        line([(22, 6), (22, 8)], IRON)
        d.point((22, 8), fill=signal)

    if level == 4:
        # Add a shallow cap and small lamps. Keep the original front face.
        line([(9, 8), (12, 5), (17, 5), (19, 7), (23, 7)], INK)
        line([(10, 8), (13, 6), (17, 6), (19, 8), (23, 8)], WOOD)
        line([(13, 6), (16, 6)], WOOD_LIGHT)
        for x in (8, 23):
            box(x, 18, x + 2, 21, INK)
            box(x + 1, 18, x + 1, 20, signal)
            d.point((x + 1, 21), fill=WOOD_LIGHT)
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
