"""Contact sheets from scan.js output: one sheet per page, frames in a grid.
usage: python3 sheet.py <scandir> <page-prefix> [cols] [frame_width]"""
import sys, glob
from PIL import Image, ImageDraw
d, prefix = sys.argv[1], sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 3
fw = int(sys.argv[4]) if len(sys.argv) > 4 else 640
fs = sorted(glob.glob(f'{d}/{prefix}_*.jpg'))
ims = [Image.open(f).convert('RGB') for f in fs]
w0, h0 = ims[0].size
fh = round(h0 * fw / w0)
rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (cols * fw + (cols - 1) * 6, rows * (fh + 18)), '#111')
dr = ImageDraw.Draw(sheet)
for i, im in enumerate(ims):
    x = (i % cols) * (fw + 6); y = (i // cols) * (fh + 18)
    sheet.paste(im.resize((fw, fh)), (x, y + 18))
    dr.text((x + 4, y + 3), fs[i].split('/')[-1], fill='#ddd')
out = f'{d}/sheet_{prefix}.jpg'
sheet.save(out, quality=78)
print(out, sheet.size)
