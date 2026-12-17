"""홈 화면 아이콘을 그린다. 사용법: python src/icons.py"""
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parent.parent
N = 1024
im = Image.new('RGB', (N, N), '#08677f')
d = ImageDraw.Draw(im)
d.ellipse((600, 210, 780, 390), fill='#ff7a4d')                      # 해
d.polygon([(250, 690), (250, 300), (560, 300), (560, 690), (460, 690), (460, 400), (350, 400), (350, 690)], fill='#ffffff')  # 행복의 문
d.rectangle((0, 690, N, N), fill='#0a4658')                          # 바다
for y, x0, x1 in ((760, 220, 620), (830, 340, 800)):
    d.rounded_rectangle((x0, y, x1, y + 26), 13, fill='#6fcfe4')
for s in (180, 192, 512):
    im.resize((s, s), Image.LANCZOS).save(R / f'icon-{s}.png', optimize=True)
