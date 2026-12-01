import random
from pathlib import Path
from PIL import Image, ImageDraw

out_dir = Path('G:/Mini_project/generated_images')
out_dir.mkdir(parents=True, exist_ok=True)

colors = [(200, 230, 240), (220, 240, 250), (180, 210, 220)]  # pastel teal/gray
for i in range(1,6):
    im = Image.new('RGB', (400,300), random.choice(colors))
    draw = ImageDraw.Draw(im)
    # abstract circles
    for _ in range(10):
        x0, y0 = random.randint(0,400), random.randint(0,300)
        radius = random.randint(20,60)
        color = (random.randint(150,200), random.randint(180,230), random.randint(180,230))
        draw.ellipse([x0-radius, y0-radius, x0+radius, y0+radius], outline=color, width=2)
    # abstract lines
    for _ in range(5):
        x1, y1 = random.randint(0,400), random.randint(0,300)
        x2, y2 = random.randint(0,400), random.randint(0,300)
        color = (random.randint(150,200), random.randint(150,200), random.randint(150,200))
        draw.line([x1,y1,x2,y2], fill=color, width=1)
    im.save(out_dir / f'img_{i:02d}.png')
