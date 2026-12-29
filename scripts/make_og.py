"""Draw docs/og.png, the 1200x630 card that link previews show. Dark card in the Applied Theory style: the wordmark, the title, one line."""
from PIL import Image, ImageDraw, ImageFont
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H = 1200, 630
BG, INK, SOFT, CARDINAL, LAND = (15, 15, 15), (241, 241, 241), (170, 170, 170), (177, 4, 14), (255, 208, 43)
HELV = "/System/Library/Fonts/Helvetica.ttc"
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
bold = ImageFont.truetype(HELV, 34, index=1)
d.text((80, 72), "applied", font=bold, fill=INK)
d.text((80 + d.textlength("applied", font=bold) + 3, 72), "theory.", font=bold, fill=CARDINAL)
big = ImageFont.truetype(HELV, 92, index=1)
d.text((80, 190), "500+ Unbuilt", font=big, fill=INK)
d.text((80, 290), "Megaprojects", font=big, fill=INK)
d.rounded_rectangle((80, 410, 80 + 180, 410 + 10), radius=5, fill=LAND)
reg = ImageFont.truetype(HELV, 30)
d.text((80, 448), "A searchable map of infrastructure, energy, industrial and", font=reg, fill=SOFT)
d.text((80, 490), "scientific projects that never started or were never finished.", font=reg, fill=SOFT)
small = ImageFont.truetype(HELV, 24)
d.text((80, 560), "megaprojects.appliedtheory.si", font=small, fill=SOFT)
img.save(ROOT / "docs" / "og.png", optimize=True)
print("wrote docs/og.png")
