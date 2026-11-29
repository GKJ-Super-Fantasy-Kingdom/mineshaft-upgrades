"""Draw original 32-pixel paid-tier buildings and the package icon."""
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFilter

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
MINE_FRAMES = 8

# Match the native Stone Vein, Gold Vein and Quarry material ramps. Each
# replacement applies only to the paid Human worksite sprites.
MINE_COLORS = {
    INK: "#060608",
    SHAFT: "#242234",
    "#493b46": "#322b28",
    WOOD_DARK: "#71413b",
    WOOD: "#bb7547",
    WOOD_LIGHT: "#dba463",
    "#c7925c": "#e3ae69",
    "#9f6947": "#995434",
    "#d4a065": "#edb875",
    IRON: "#4a5462",
    IRON_LIGHT: "#8b93af",
    STONE: "#6d758d",
    STONE_LIGHT: "#b3b9d1",
    "#7b6c62": "#686078",
    "#ae9780": "#a7a0b5",
    SLATE: "#354853",
    "#59727d": "#537883",
    SLATE_LIGHT: "#8cb0b4",
    BRASS: "#f9a31b",
    BRASS_LIGHT: "#ffd541",
    "#ffe6a4": "#ffeb9d",
    "#88632e": "#be6817",
    "#ce9e46": "#fa6a0a",
    "#ffd66b": "#ffd541",
}

# Use the constructed Sludge Pit's ink and Ooze colors, with dark metal and
# bone accents from the Undead Sewers and Boneyard.
OOZE_COLORS = {
    INK: "#060608",
    "#3d414b": "#1c1f24",
    "#565461": "#333941",
    "#434954": "#1c1f24",
    STONE: "#4a5462",
    STONE_LIGHT: "#8b93af",
    "#b2afba": "#b3b9d1",
    SLATE: "#4a5462",
    SLATE_LIGHT: "#8b93af",
    "#354853": "#333941",
    "#9cabb2": "#b3b9d1",
    IRON: "#333941",
    IRON_LIGHT: "#6d758d",
    WOOD: "#523632",
    WOOD_LIGHT: "#bb7547",
    BRASS_LIGHT: "#dfded2",
    "#434e39": "#14a02e",
    WATER: "#9cdb43",
    WATER_LIGHT: "#d6f264",
    "#8eac5a": "#59c135",
    "#ddf397": "#d6f264",
}


def apply_palette(image, colors):
    palette = {ImageColor.getcolor(old, "RGBA"): ImageColor.getcolor(new, "RGBA")
               for old, new in colors.items()}
    image.putdata([palette.get(pixel, pixel) for pixel in image.getdata()])


def soften_interior_ink(image, seam_color="#493b46"):
    """Reserve hard ink for the silhouette and use a softer tone for interior seams."""
    interior = image.getchannel("A").filter(ImageFilter.MinFilter(3)).load()
    pixels = image.load()
    outline = (*ImageColor.getrgb(INK), 255)
    seam = (*ImageColor.getrgb(seam_color), 255)
    for y in range(1, image.height - 1):
        for x in range(1, image.width - 1):
            if interior[x, y] == 255 and pixels[x, y] == outline:
                pixels[x, y] = seam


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


def mineral_outcrops(draw, site, level):
    """Frame the shaft with small outcrops outside its pillars and side stations."""
    left_top = 17 if level == 2 else 18
    right_top = 19 if level < 4 else 20
    for x, y in ((0, left_top), (28, right_top)):
        ridge = 1 if x == 0 else 2
        draw.polygon(((x, y + 2), (x + ridge, y), (x + 3, y + 1),
                      (x + 3, y + 3), (x, y + 3)), fill=INK)
        draw.line(((x + 1, y + 2), (x + 2, y + 2)), fill=STONE)
        draw.point((x + ridge, y + 1), fill=STONE_LIGHT)
        if site == "Gold":
            draw.point((x + 1, y + 2), fill="#ffd66b" if x == 0 else "#ce9e46")


def draw_mine_motion(draw, site, level, frame):
    if level == 2:
        # The work lantern swings inside the doorway, under the timber header.
        x = (16, 17, 18, 17, 16, 15, 14, 15)[frame]
        draw.line(((16, 14), (x, 17)), fill=IRON_LIGHT)
        draw.rectangle((x - 1, 17, x + 1, 19), fill="#141013")
        draw.point((x, 18), fill=BRASS_LIGHT)
        return

    if level == 3:
        # The drum turns as the rope pays out and winds the ore bucket back up.
        draw.ellipse((14, 10, 20, 16), fill=INK)
        draw.ellipse((15, 11, 19, 15), fill="#a76321")
        spoke = ((17, 11), (18, 12), (19, 13), (18, 14),
                 (17, 15), (16, 14), (15, 13), (16, 12))[frame]
        draw.line(((17, 13), spoke), fill=BRASS_LIGHT)
        draw.point((17, 13), fill=IRON_LIGHT)
        y = (17, 18, 20, 21, 21, 20, 18, 17)[frame]
        draw.line(((18, 15), (18, y)), fill=IRON_LIGHT)
        draw.rectangle((16, y, 20, y + 2), fill="#141013")
        draw.line(((17, y + 1), (19, y + 1)), fill=STONE_LIGHT if site == "Stone" else BRASS_LIGHT)
        draw.line(((17, y + 2), (19, y + 2)), fill=IRON)
        return

    # A guided crosshead cycles just inside the iron-lined portal.
    y = (17, 18, 19, 20, 20, 19, 18, 17)[frame]
    for x in (13, 19):
        draw.line(((x, 15), (x, 21)), fill=IRON)
        draw.line(((x, 15), (x, y)), fill=IRON_LIGHT)
    draw.rectangle((13, y, 19, y + 1), fill="#141013")
    draw.line(((14, y), (18, y)), fill=SLATE_LIGHT)
    draw.point((16, y + 1), fill=BRASS_LIGHT)


def mineshaft_sprite(site, level, frame):
    image = Image.new("RGBA", (32, 32))
    draw = ImageDraw.Draw(image)
    light = "#ffe6a4"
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
                  (26, 21), (23, 23), (8, 23), (5, 21)), fill=wall, outline=INK)
    draw.polygon(((10, 23), (10, 15), (12, 13), (20, 13),
                  (22, 15), (22, 23)), fill=INK)
    draw.polygon(((12, 22), (12, 16), (14, 14), (18, 14),
                  (20, 16), (20, 22)), fill=SHAFT)
    if level == 4:
        # Battered stone piers carry the wide canopy and frame an iron-lined portal.
        for x in (5, 22):
            facing_block(draw, x, 13, x + 4, 23, ledge, wall)
            draw.line(((x + 1, 17), (x + 3, 17)), fill=IRON)
            draw.line(((x + 1, 21), (x + 3, 21)), fill=IRON)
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
                      (26, 14), (5, 14)), fill=WOOD, outline=INK)
        draw.polygon(((7, 10), (10, 6), (21, 6), (24, 10)), fill=WOOD_LIGHT)
        draw.line(((10, 7), (20, 7)), fill="#c7925c")
        draw.line(((9, 8), (22, 8)), fill="#9f6947")
        draw.line(((12, 9), (16, 9)), fill="#d4a065")
        draw.line(((18, 10), (22, 10)), fill="#9f6947")
        draw.point((15, 6), fill="#9f6947")
        draw.point((19, 9), fill=WOOD_DARK)
        draw.line(((7, 11), (24, 11)), fill="#d4a065")
        draw.rectangle((6, 12, 25, 13), fill=WOOD)
        draw.line(((12, 12), (16, 12)), fill=WOOD_LIGHT)
        draw.line(((18, 13), (21, 13)), fill=WOOD_DARK)
        for x in (8, 23):
            draw.point((x, 13), fill=IRON_LIGHT)
        for x in (7, 24):
            draw.point((x, 18), fill=WOOD_DARK)
            draw.point((x, 20), fill=WOOD_LIGHT)
    else:
        if level == 3:
            # A low stepped hood sits on the masonry. The drum is mounted under the eave.
            draw.polygon(((5, 10), (8, 6), (11, 6), (13, 3), (19, 3),
                          (22, 6), (24, 6), (27, 10), (27, 14), (5, 14)),
                         fill=wall, outline=INK)
            draw.polygon(((7, 9), (9, 7), (13, 7), (14, 5), (19, 5),
                          (21, 7), (23, 7), (25, 9)), fill=wall)
            draw.line(((14, 5), (19, 5)), fill=ledge)
            draw.line(((9, 8), (13, 8)), fill=ledge)
            draw.line(((21, 8), (23, 8)), fill=ledge)
            draw.line(((6, 10), (26, 10)), fill=IRON_LIGHT)
            draw.rectangle((6, 11, 26, 13), fill=wall)
            draw.line(((8, 12), (22, 12)), fill=IRON)
        else:
            # A low, broad sheet-metal canopy recedes from a straight front eave.
            draw.polygon(((3, 9), (8, 4), (23, 4), (28, 9),
                          (28, 13), (3, 13)), fill=SLATE, outline=INK)
            draw.polygon(((6, 8), (9, 5), (22, 5), (25, 8)), fill="#59727d")
            draw.line(((9, 5), (22, 5)), fill=SLATE_LIGHT)
            draw.line(((11, 6), (10, 8)), fill=SLATE)
            draw.line(((16, 6), (16, 8)), fill=SLATE)
            draw.line(((21, 6), (22, 8)), fill=SLATE)
            draw.line(((4, 9), (27, 9)), fill=SLATE_LIGHT)
            draw.rectangle((4, 10, 27, 12), fill=wall)
            for x in (7, 23):
                draw.rectangle((x, 11, x + 1, 12), fill=light)
            draw.line(((13, 11), (18, 11)), fill=BRASS)

    draw_mine_motion(draw, site, level, frame)
    mineral_outcrops(draw, site, level)
    ore_stock(draw, site, level)
    mine_supply(draw, level, light)
    soften_interior_ink(image)
    apply_palette(image, MINE_COLORS)
    return image


def ooze_sprite(level, lit):
    image = Image.new("RGBA", (32, 32))
    draw = ImageDraw.Draw(image)
    light = "#ddf397" if lit else "#8eac5a"
    # The native wheel sits over the liquid. The light rim is a top plane, the dark band a front wall.
    draw.polygon(((8, 9), (23, 9), (27, 13), (27, 24),
                  (23, 29), (8, 29), (4, 24), (4, 13)), fill="#565461", outline=INK)
    draw.polygon(((9, 10), (22, 10), (26, 13), (26, 22),
                  (22, 26), (9, 26), (5, 22), (5, 13)), fill=STONE_LIGHT)
    draw.polygon(((10, 12), (21, 12), (24, 15), (24, 21),
                  (21, 24), (10, 24), (7, 21), (7, 15)), fill="#434e39")
    draw.polygon(((10, 13), (21, 13), (23, 15), (23, 21),
                  (21, 23), (10, 23), (8, 21), (8, 15)), fill=WATER)
    draw.line(((10, 22), (12, 23), (20, 23), (22, 21)), fill=WATER_LIGHT)
    draw.line(((10, 25), (21, 25)), fill="#b2afba")
    draw.line(((9, 27), (22, 27)), fill=STONE)
    draw.point((9, 18), fill=light)
    draw.point((22, 19), fill=light)

    if level == 2:
        # The tray and open pail show their tops from the same camera angle.
        facing_block(draw, 1, 24, 6, 29, WOOD_LIGHT, WOOD)
        draw.point((3, 26), fill=light)
        draw.rectangle((26, 25, 30, 30), fill=WOOD, outline=INK)
        draw.ellipse((26, 23, 30, 27), fill=WOOD_LIGHT, outline=INK)
        draw.line(((27, 25), (29, 25)), fill=WATER)
    elif level == 3:
        # A bolted pump connects to the rim, with a separate stop valve and receiving canister.
        draw.line(((8, 26), (10, 27), (21, 27), (23, 26)), fill=IRON_LIGHT)
        draw.rectangle((24, 11, 31, 22), fill=SLATE, outline=INK)
        draw.line(((26, 14), (26, 19)), fill=SLATE_LIGHT)
        draw.line(((30, 13), (30, 21)), fill="#354853")
        draw.ellipse((24, 8, 31, 13), fill=SLATE_LIGHT, outline=INK)
        draw.line(((26, 9), (29, 9)), fill="#9cabb2")
        draw.point((27, 10), fill=light)
        draw.line(((25, 18), (30, 18)), fill="#354853")
        draw.line(((27, 21), (27, 23), (23, 23)), fill=IRON_LIGHT)
        facing_block(draw, 1, 17, 6, 23, IRON_LIGHT, IRON)
        draw.line(((2, 19), (5, 19)), fill=BRASS_LIGHT)
        facing_block(draw, 24, 25, 30, 31, IRON_LIGHT, SLATE)
        draw.point((27, 28), fill=light)
    else:
        # Paired filter housings feed the basin. The wide front apron has a drain grate.
        for left in (1, 23):
            facing_block(draw, left, 8, left + 7, 23, STONE_LIGHT, SLATE, depth=6)
            draw.line(((left + 2, 10), (left + 5, 10)), fill=SLATE)
            draw.line(((left + 2, 12), (left + 5, 12)), fill=SLATE)
            draw.line(((left + 1, 14), (left + 6, 14)), fill="#b2afba")
            draw.line(((left + 1, 21), (left + 6, 21)), fill="#354853")
            draw.rectangle((left + 2, 17, left + 4, 18), fill=light)
            facing_block(draw, left + 1, 25, left + 6, 30, SLATE_LIGHT, IRON)
            draw.point((left + 3, 28), fill=light)
        facing_block(draw, 8, 25, 23, 31, STONE_LIGHT, STONE, depth=4)
        for x in range(11, 21, 2):
            draw.line(((x, 27), (x, 29)), fill="#434954")
    soften_interior_ink(image, "#3d414b")
    apply_palette(image, OOZE_COLORS)
    return image


def main():
    for site in ("Stone", "Gold", "Ooze"):
        for level in range(2, 5):
            frame_count = 2 if site == "Ooze" else MINE_FRAMES
            atlas = Image.new("RGBA", (32 * frame_count, 32))
            for frame in range(frame_count):
                sprite = (ooze_sprite(level, lit=bool(frame)) if site == "Ooze"
                          else mineshaft_sprite(site, level, frame))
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
