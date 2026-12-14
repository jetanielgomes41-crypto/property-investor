"""Draws the Property Investor icon (a house with a red rising arrow, the Eiger record red) so no image file is stored in the repository."""
import os
from PIL import Image, ImageDraw

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 1024
RED, WHITE, GLACIER, SHADOW, BLACK = (255, 0, 0, 255), (255, 255, 255, 255), (184, 184, 184, 255), (77, 77, 77, 255), (0, 0, 0, 255)
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle((40, 40, S - 40, S - 40), radius=200, fill=BLACK, outline=SHADOW, width=18)
d.polygon([(512, 190), (170, 480), (170, 530), (250, 530), (250, 840), (450, 840), (450, 640), (574, 640), (574, 840), (774, 840),
           (774, 530), (854, 530), (854, 480)], fill=WHITE)
d.rounded_rectangle((300, 570, 400, 670), radius=14, fill=GLACIER)
d.rounded_rectangle((624, 570, 724, 670), radius=14, fill=GLACIER)
# the rising arrow: the house is an investment
d.line([(560, 360), (680, 250), (760, 300), (880, 170)], fill=BLACK, width=74, joint="curve")
d.line([(560, 360), (680, 250), (760, 300), (880, 170)], fill=RED, width=46, joint="curve")
d.polygon([(905, 140), (800, 160), (885, 245)], fill=RED, outline=BLACK)
img.save(os.path.join(here, "icon.png"))
img.save(os.path.join(here, "icon.ico"), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print("icon made")
