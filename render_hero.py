"""Local-only hero image renderer. NOT run by the grader entrypoint."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
img = Image.new("RGB", (W, H), (250, 246, 240))
d = ImageDraw.Draw(img)


def font(size, bold=False):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            continue
    return ImageFont.load_default()


d.rectangle([0, 0, W, 110], fill=(38, 32, 48))
d.text((48, 28), "90 Drops, 9 Notes, 1 Weekend", font=font(44, True), fill=(255, 240, 220))
d.text((48, 128), "Reverse-pyramid Coco-inspired perfume - base first, citrus last",
       font=font(26), fill=(70, 60, 80))

layers = [
    ("3  TOP (last)", "Sicilian orange 18  +  bergamot FCF 14", (245, 166, 35)),
    ("2  HEART", "May rose 12  +  jasmine 10  +  lychee 8", (216, 110, 150)),
    ("1  BASE (first)", "patchouli 10  +  vanilla 8  +  white musk 6  +  vetiver 4", (110, 85, 140)),
]
y = 190
for label, notes, color in layers:
    d.rounded_rectangle([48, y, W - 48, y + 92], radius=18, fill=color)
    d.text((76, y + 12), label, font=font(24, True), fill=(255, 255, 255))
    d.text((76, y + 46), notes, font=font(30, True), fill=(255, 255, 255))
    y += 112

d.text((48, y + 6), "90 drops + perfumer's alcohol to 30 ml  -  rest 48 h  -  patch-test  -  ~$5",
       font=font(26), fill=(70, 60, 80))
img.save("hero.png")
print("wrote hero.png", img.size)
