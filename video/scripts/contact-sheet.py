import sys, glob, os
from PIL import Image, ImageDraw

folder, output = sys.argv[1], sys.argv[2]
columns = int(sys.argv[3]) if len(sys.argv) > 3 else 3
files = sorted(glob.glob(os.path.join(folder, 'frame-*.png')))
thumb_width = 640
thumbs = []
for path in files:
    image = Image.open(path).convert('RGB')
    image = image.resize((thumb_width, int(image.height * thumb_width / image.width)))
    frame = int(os.path.basename(path)[6:10])
    ImageDraw.Draw(image).rectangle((0, 0, 150, 22), fill=(0, 0, 0))
    ImageDraw.Draw(image).text((6, 5), f'f{frame}  {frame / 60:.2f}s', fill=(255, 255, 0))
    thumbs.append(image)
rows = (len(thumbs) + columns - 1) // columns
height = thumbs[0].height
sheet = Image.new('RGB', (columns * thumb_width + (columns - 1) * 6, rows * height + (rows - 1) * 6), (30, 30, 30))
for index, image in enumerate(thumbs):
    sheet.paste(image, ((index % columns) * (thumb_width + 6), (index // columns) * (height + 6)))
sheet.save(output, quality=88)
print(output, len(thumbs))
