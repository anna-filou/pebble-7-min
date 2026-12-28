# Draws the store banner (720 x 320): three screenshots at full size, with rounded corners
# (radius 14) in borders 8 wide (outer radius 22), on the store icon's colour, with a label
# above each (notes/preferences.md). Run in apps/work-it: python3 design/draw-banner.py
from PIL import Image, ImageDraw, ImageFont

BACKGROUND = '#55AAFF'  # Picton Blue, as the store icons
BORDER = '#0055AA'      # Cobalt Blue, a darker shade of it
SHOTS = [('Pick a workout', 'screenshots/emery_5_list.png'),
         ('Follow the figure', 'screenshots/emery_3_bar.png'),
         ('See what comes next', 'screenshots/emery_4_next.png')]
FONT = ImageFont.truetype('design/fonts/BarlowSemiCondensed-Medium.ttf', 23)  # OFL
W, H, BORDER_W, RADIUS, TOP, GAP, LABEL_Y = 720, 320, 8, 14, 58, 18, 30
S = 4  # draw the curves 4 times larger, then shrink them, for smooth edges


def rounded(w, h, radius):
    mask = Image.new('L', (w * S, h * S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * S - 1, h * S - 1), radius * S, fill=255)
    return mask.resize((w, h), Image.LANCZOS)


banner = Image.new('RGB', (W, H), BACKGROUND)
draw = ImageDraw.Draw(banner)
for i, (label, path) in enumerate(SHOTS):
    shot = Image.open(path).convert('RGB')
    w, h = shot.size
    outer_w, outer_h = w + 2 * BORDER_W, h + 2 * BORDER_W
    x = GAP + i * (outer_w + GAP)
    banner.paste(BORDER, (x, TOP, x + outer_w, TOP + outer_h),
                 rounded(outer_w, outer_h, RADIUS + BORDER_W))
    banner.paste(shot, (x + BORDER_W, TOP + BORDER_W), rounded(w, h, RADIUS))
    draw.text((x + outer_w / 2, LABEL_Y), label, font=FONT, fill='black', anchor='mm')
banner.save('design/banner-720x320.png')
