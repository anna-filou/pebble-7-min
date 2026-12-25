# Draws the launcher icon (25 x 25, a 7 in the app's frame) and the store icons that match it.
# The store icons are the same pixel art scaled x2 (80 x 80) and x4 (144 x 144) in whole pixels,
# centred on one flat light colour from the Pebble palette, as in the other PET Projects apps.
# Run from apps/7-min-workout: python3 design/icons/draw-icons.py
from PIL import Image, ImageDraw

BACKGROUND = '#55FF55'  # Screamin Green
BLACK, WHITE, CLEAR = (0, 0, 0, 255), (255, 255, 255, 255), (0, 0, 0, 0)

SEVEN = '''
###########
###########
###########
........###
.......####
.......###.
......####.
......###..
.....####..
.....###...
....####...
....###....
....###....
'''.split()


# White, with the app's frame: a part of the time has run out. It is as thick as in 3 Tasks' icon.
icon = Image.new('RGBA', (25, 25), CLEAR)
draw = ImageDraw.Draw(icon)
draw.rectangle((1, 1, 23, 23), fill=BLACK)
draw.rectangle((3, 3, 21, 21), fill=WHITE)
draw.rectangle((1, 1, 11, 2), fill=WHITE)
draw.rectangle((1, 1, 2, 8), fill=WHITE)
for y, row in enumerate(SEVEN):
    for x, cell in enumerate(row):
        if cell == '#':
            icon.putpixel((7 + x, 6 + y), BLACK)
icon.save('resources/images/menu_icon.png')

art = icon.crop((1, 1, 24, 24))
for size, scale in ((80, 2), (144, 4)):
    big = art.resize((23 * scale, 23 * scale), Image.NEAREST)
    out = Image.new('RGB', (size, size), BACKGROUND)
    out.paste(big, ((size - 23 * scale) // 2,) * 2, big)
    out.save('design/icons/store-icon-%d.png' % size)
