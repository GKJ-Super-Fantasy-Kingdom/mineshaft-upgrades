"""Draw original 32-pixel paid-tier buildings and the package icon."""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
INK = "#211b23"
SHAFT = "#27202a"
WOOD_DARK = "#55382e"
WOOD = "#80543d"
WOOD_LIGHT = "#bb8554"
IRON = "#4c505d"
IRON_LIGHT = "#8d929e"
STONE = "#696674"
STONE_LIGHT = "#9a97a4"
SLATE = "#405866"
SLATE_LIGHT = "#77909b"
BRASS = "#c68b4b"
BRASS_LIGHT = "#e7bd75"
WATER = "#638b32"
WATER_LIGHT = "#a9ca5a"


def facing_block(draw, left, top, right, bottom, cap, face, depth=3):
    """Paint a horizontal top plane and the vertical face underneath it."""
    front = top + depth
    bevel = 2 if right - left >= 5 else 1
    draw.rectangle((left, top, right, bottom), fill=INK)
    draw.rectangle((left + 1, front + 1, right - 1, bottom - 1), fill=face)
    draw.polygon(((left + bevel, top + 1), (right - bevel, top + 1),
                  (right - 1, front), (left + 1, front)), fill=cap)


def ore_stock(draw, site, level):
    """Keep the ore station clear of the doorway and its loading apron."""
    ore_dark, ore_light = ("#88632e", "#ffd66b") if site == "Gold" else (STONE, STONE_LIGHT)
    if level == 4:
        # A two-bin sorter has a waist-high frame with separate trays above it.
        facing_block(draw, 0, 25, 9, 30, SLATE_LIGHT, IRON)
        draw.rectangle((2, 27, 3, 28), fill=ore_dark)
        draw.rectangle((6, 27, 7, 28), fill=ore_dark)
        draw.point((2, 27), fill=ore_light)
        draw.point((7, 27), fill=ore_light)
        draw.line(((4, 27), (4, 29)), fill=SLATE_LIGHT)
        return

    carrier = WOOD if level == 2 else IRON
    light = WOOD_LIGHT if level == 2 else IRON_LIGHT
    facing_block(draw, 1, 25, 8, 30, light, carrier)
    draw.polygon(((2, 28), (3, 26), (5, 27), (6, 26), (7, 27), (7, 28)), fill=ore_dark)
    draw.point((3, 26), fill=ore_light)
    draw.line(((5, 27), (6, 26)), fill=ore_light)
    if level == 3:
        draw.line(((2, 30), (3, 30)), fill=IRON_LIGHT)
        draw.line(((6, 30), (7, 30)), fill=IRON_LIGHT)


def mine_supply(draw, level, light):
    if level == 2:
        # Open tool barrel. The oval opening lies above the barrel's shaded face.
        draw.rectangle((25, 26, 29, 30), fill=INK)
        draw.rectangle((26, 27, 28, 29), fill=WOOD)
        draw.ellipse((25, 25, 29, 28), fill=INK)
        draw.line(((26, 26), (28, 26)), fill=WOOD_LIGHT)
        draw.point((27, 29), fill=IRON_LIGHT)
    elif level == 3:
        facing_block(draw, 24, 25, 30, 31, WOOD_LIGHT, WOOD)
        draw.line(((25, 29), (29, 29)), fill=IRON_LIGHT)
        draw.point((27, 28), fill=BRASS_LIGHT)
    else:
        facing_block(draw, 24, 25, 30, 31, SLATE_LIGHT, IRON)
        draw.line(((25, 29), (29, 29)), fill=SLATE_LIGHT)
        draw.point((28, 28), fill=light)


def mineshaft_sprite(site, level, lit):
    image = Image.new("RGBA", (32, 32))
    draw = ImageDraw.Draw(image)
    light = "#ffe6a4" if lit else BRASS
    mineral_wall, mineral_edge = ("#7b6c62", "#ae9780") if site == "Gold" else (STONE, STONE_LIGHT)
    wall = WOOD if level == 2 else mineral_wall
    ledge = WOOD_LIGHT if level == 2 else mineral_edge

    # One shallow landing recedes into the doorway, clear of the side stations.
    landing = WOOD_DARK if level == 2 else IRON
    draw.polygon(((12, 20), (19, 20), (21, 28), (19, 30),
                  (12, 30), (10, 28)), fill=INK)
    draw.polygon(((13, 21), (18, 21), (20, 27), (19, 28),
                  (12, 28), (11, 27)), fill=landing)
    draw.line(((12, 28), (19, 28)), fill=WOOD if level == 2 else ledge)
    if level >= 3:
        draw.line(((12, 26), (19, 26)), fill=STONE
                  if level == 3 else SLATE_LIGHT)
        draw.point((16, 27), fill=INK)

    # Foundation, portal and two facing posts share the same grounded opening.
    draw.polygon(((5, 12), (8, 9), (23, 9), (26, 12),
                  (26, 21), (23, 23), (8, 23), (5, 21)), fill=INK)
    draw.rectangle((6, 13, 25, 21), fill=wall)
    draw.polygon(((10, 23), (10, 15), (12, 13), (20, 13),
                  (22, 15), (22, 23)), fill=INK)
    draw.polygon(((12, 22), (12, 16), (14, 14), (18, 14),
                  (20, 16), (20, 22)), fill=SHAFT)
    if level == 4:
        # Battered stone piers carry the wide canopy and frame an iron-lined portal.
        for x in (4, 22):
            facing_block(draw, x, 13, x + 5, 23, ledge, wall)
            draw.line(((x + 1, 17), (x + 4, 17)), fill=IRON)
            draw.line(((x + 1, 21), (x + 4, 21)), fill=IRON)
            draw.point((x + 1, 15), fill=ledge)
        draw.line(((10, 22), (10, 17), (13, 14), (18, 14),
                   (21, 17), (21, 22)), fill=IRON_LIGHT)
    else:
        for x in (6, 22):
            facing_block(draw, x, 13, x + 3, 23, ledge, wall)
            draw.line(((x + 1, 16), (x + 1, 19)), fill=ledge)
            if level == 3:
                draw.point((x + 2, 17), fill=INK)
                draw.point((x + 2, 20), fill=INK)

    if level == 2:
        draw.polygon(((5, 11), (9, 5), (22, 5), (26, 11),
                      (26, 14), (5, 14)), fill=INK)
        draw.polygon(((7, 10), (10, 6), (21, 6), (24, 10)), fill=WOOD_LIGHT)
        draw.line(((9, 8), (22, 8)), fill="#a7724b")
        draw.line(((7, 11), (24, 11)), fill="#d4a065")
        draw.rectangle((6, 12, 25, 13), fill=WOOD)
        for x in (8, 23):
            draw.point((x, 13), fill=IRON_LIGHT)
    else:
        if level == 3:
            facing_block(draw, 5, 8, 26, 14, ledge, wall)
            draw.line(((8, 10), (12, 10)), fill=wall)
            draw.line(((20, 10), (23, 10)), fill=wall)
            # A compact pithead frame carries a visible axle above the stone portal.
            for x in (10, 20):
                draw.rectangle((x, 4, x + 2, 10), fill=INK)
                draw.line(((x + 1, 5), (x + 1, 9)), fill=IRON_LIGHT)
            facing_block(draw, 9, 2, 23, 6, IRON_LIGHT, IRON, depth=2)
            draw.ellipse((16, 4, 21, 9), fill=INK)
            draw.ellipse((17, 5, 20, 8), fill=BRASS)
            draw.point((18, 6), fill=light)
        else:
            draw.polygon(((3, 10), (8, 3), (12, 1), (21, 1),
                          (25, 3), (28, 10), (28, 14), (3, 14)), fill=INK)
            draw.polygon(((5, 10), (10, 3), (12, 2), (21, 2),
                          (24, 4), (26, 10)), fill=SLATE)
            draw.polygon(((11, 4), (13, 2), (20, 2), (23, 4)), fill=SLATE_LIGHT)
            draw.line(((9, 6), (23, 6)), fill=SLATE_LIGHT)
            draw.line(((7, 9), (24, 9)), fill=SLATE_LIGHT)
            draw.line(((15, 5), (15, 8)), fill=IRON)
            draw.line(((19, 7), (20, 9)), fill=IRON)
            draw.line(((4, 11), (27, 11)), fill=SLATE_LIGHT)
            draw.rectangle((4, 12, 27, 13), fill=wall)
            for x in (7, 23):
                draw.rectangle((x, 12, x + 1, 13), fill=light)
            draw.line(((13, 12), (18, 12)), fill=BRASS)

    ore_stock(draw, site, level)
    mine_supply(draw, level, light)
    return image


def ooze_sprite(level, lit):
    image = Image.new("RGBA", (32, 32))
    draw = ImageDraw.Draw(image)
    light = "#ddf397" if lit else "#8eac5a"
    # The wheel is a separate native renderer. Its center stays open above the liquid.
    draw.polygon(((8, 9), (23, 9), (27, 13), (27, 24),
                  (23, 29), (8, 29), (4, 24), (4, 13)), fill=INK)
    draw.polygon(((9, 10), (22, 10), (26, 13), (26, 23),
                  (22, 28), (9, 28), (5, 23), (5, 13)), fill=STONE)
    draw.polygon(((9, 10), (22, 10), (26, 13), (23, 14),
                  (8, 14), (5, 13)), fill=STONE_LIGHT)
    draw.polygon(((9, 14), (22, 14), (24, 16), (24, 22),
                  (21, 26), (10, 26), (7, 22), (7, 16)), fill=INK)
    draw.polygon(((10, 15), (21, 15), (23, 17), (23, 22),
                  (21, 25), (10, 25), (8, 22), (8, 17)), fill=WATER)
    draw.line(((11, 24), (20, 24)), fill=WATER_LIGHT)
    draw.point((9, 19), fill=light)
    draw.point((22, 20), fill=light)

    if level == 2:
        # A low capped rim, a sample tray and an open collection pail.
        draw.line(((8, 26), (10, 27), (21, 27), (23, 26)), fill=STONE_LIGHT)
        facing_block(draw, 1, 24, 6, 29, WOOD_LIGHT, WOOD)
        draw.point((3, 26), fill=light)
        draw.rectangle((26, 25, 30, 30), fill=INK)
        draw.rectangle((27, 26, 29, 29), fill=WOOD)
        draw.ellipse((26, 23, 30, 27), fill=INK)
        draw.line(((27, 25), (29, 25)), fill=WATER_LIGHT)
    elif level == 3:
        # A bolted pump connects to the rim, with a separate stop valve and receiving canister.
        draw.line(((7, 25), (10, 27), (21, 27), (23, 25)), fill=IRON_LIGHT)
        draw.rectangle((24, 11, 31, 22), fill=INK)
        draw.rectangle((25, 12, 30, 21), fill=SLATE)
        draw.line(((26, 14), (26, 19)), fill=SLATE_LIGHT)
        draw.ellipse((24, 8, 31, 13), fill=INK)
        draw.ellipse((25, 9, 30, 12), fill=SLATE_LIGHT)
        draw.point((27, 10), fill=light)
        draw.line(((24, 18), (30, 18)), fill=INK)
        draw.line(((27, 21), (27, 23), (23, 23)), fill=IRON_LIGHT)
        facing_block(draw, 1, 17, 6, 23, IRON_LIGHT, IRON)
        draw.line(((2, 19), (5, 19)), fill=BRASS_LIGHT)
        facing_block(draw, 24, 25, 30, 31, IRON_LIGHT, SLATE)
        draw.point((27, 28), fill=light)
    else:
        # Paired filter housings feed the basin. The wide front apron has a drain grate.
        for left in (1, 23):
            facing_block(draw, left, 9, left + 7, 23, STONE_LIGHT, SLATE, depth=5)
            draw.line(((left + 2, 11), (left + 5, 11)), fill=SLATE)
            draw.line(((left + 2, 13), (left + 5, 13)), fill=SLATE)
            draw.line(((left + 1, 21), (left + 6, 21)), fill=INK)
            draw.rectangle((left + 2, 17, left + 4, 18), fill=light)
            facing_block(draw, left + 1, 25, left + 6, 30, SLATE_LIGHT, IRON)
            draw.point((left + 3, 28), fill=light)
        facing_block(draw, 8, 25, 23, 31, STONE_LIGHT, STONE, depth=4)
        for x in range(11, 21, 2):
            draw.line(((x, 27), (x, 29)), fill=INK)
    return image


def main():
    for site in ("Stone", "Gold", "Ooze"):
        for level in range(2, 5):
            atlas = Image.new("RGBA", (64, 32))
            for frame in range(2):
                sprite = (ooze_sprite(level, lit=bool(frame)) if site == "Ooze"
                          else mineshaft_sprite(site, level, lit=bool(frame)))
                atlas.paste(sprite, (frame * 32, 0))
            atlas.save(ROOT / f"{site}{level}.png")

    icon = Image.new("RGB", (64, 64), INK)
    draw = ImageDraw.Draw(icon)
    draw.rounded_rectangle((3, 3, 60, 60), radius=8, fill="#302639", outline="#876550", width=2)
    draw.polygon([(11, 48), (15, 25), (25, 15), (40, 15), (51, 27), (54, 48)],
                 fill="#515265", outline="#17131d", width=2)
    draw.rectangle((23, 26, 42, 48), fill="#191821")
    draw.rectangle((18, 22, 46, 26), fill="#b47a51", outline="#724734")
    draw.line([(24, 45), (19, 52), (47, 52), (40, 45)], fill="#96969f", width=2)
    draw.rectangle((44, 29, 47, 34), fill="#edc86a")
    icon.resize((256, 256), Image.Resampling.NEAREST).save(ROOT.parent / "thunderstore/icon.png")


if __name__ == "__main__":
    main()
