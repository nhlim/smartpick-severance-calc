#!/usr/bin/env python3
"""OG 이미지(1200x630) 생성 — 2026 퇴직금·퇴직소득세 계산기"""
from PIL import Image, ImageDraw, ImageFont
import random

W, H = 1200, 630
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
OUT = "/workspace/work/severance-calc/og.png"


def f(size):
    return ImageFont.truetype(FONT, size)


def bold(d, xy, text, font, fill, anchor="la", sw=2):
    d.text(xy, text, font=font, fill=fill, anchor=anchor,
           stroke_width=sw, stroke_fill=fill)


img = Image.new("RGB", (W, H), "#0d2a4a")
d = ImageDraw.Draw(img)

top, bot = (13, 42, 74), (122, 90, 16)
for y in range(H):
    t = y / (H - 1)
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# 금빛 글로우
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r in range(400, 0, -6):
    a = int(30 * (1 - r / 400))
    gd.ellipse([W - 140 - r, -190 - r, W - 140 + r, -190 + r], fill=(255, 196, 60, a))
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img)

random.seed(9)
for _ in range(80):
    x, y = random.randint(0, W), random.randint(0, H)
    r = random.choice([1, 1, 1, 2])
    d.ellipse([x, y, x + r, y + r], fill=(255, 255, 255, random.randint(18, 60)))

# 상단 배지 — 동전 아이콘
bx, by, bw, bh = 80, 56, 468, 54
d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=27, fill=(255, 255, 255))
ix, iy = bx + 26, by + 11
d.ellipse([ix, iy, ix + 32, iy + 34], fill="#e0a100")
d.ellipse([ix + 5, iy + 5, ix + 27, iy + 29], outline=(255, 255, 255), width=3)
d.text((bx + 72, by + bh / 2), "2026년 세법·근로기준법 기준", font=f(24),
       fill="#8a5c05", anchor="lm")

# 제목
bold(d, (78, 138), "퇴직금 계산기", f(88), "#ffffff", sw=2)
d.text((82, 250), "세전 퇴직금부터 퇴직소득세·실수령액까지", font=f(33), fill="#e3d5b6")

# 결과 카드
cx, cy, cw, ch = 80, 322, 1040, 190
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
od.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=26, fill=(255, 255, 255, 24))
od.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=26, outline=(255, 255, 255, 58), width=2)
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
d = ImageDraw.Draw(img)

d.text((cx + 42, cy + 28), "예상 세전 퇴직금 (예시)", font=f(25), fill="#d6c59e")
bold(d, (cx + 38, cy + 64), "36,818,791원", f(54), "#ffcf7a", sw=1)
d.text((cx + 46, cy + 146), "재직 10년 9개월 · 월급 350만 원", font=f(23), fill="#e0d3b3")

d.line([(cx + 470, cy + 40), (cx + 470, cy + ch - 40)], fill=(255, 255, 255, 60), width=2)
d.text((cx + 512, cy + 34), "예상 퇴직소득세 (지방세 포함)", font=f(23), fill="#d6c59e")
bold(d, (cx + 510, cy + 74), "316,415원", f(48), "#ffffff", sw=1)
d.text((cx + 512, cy + 138), "실수령액 36,502,376원", font=f(23), fill="#e0d3b3")

# 하단 브랜드
d.text((80, 566), "스마트픽 생활연구소  ·  smartpick-severance-calc.pages.dev", font=f(22), fill="#bda877")

img.save(OUT, "PNG", optimize=True)
print("saved", img.size, OUT)
