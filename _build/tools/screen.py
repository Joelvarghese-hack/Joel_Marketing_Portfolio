"""Find the blank screen in a clip's last frame: python3 tools/screen.py clip.mp4 media/skills/ux-web [-p]
Saves the frame as the closing still and its screen position as screen.json, so the typed words always sit on the screen."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
src, d, p = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else '')
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', d)
t = f'/tmp/last{os.getpid()}.png'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.06', '-i', src, '-update', '1', '-frames:v', '1', t], check=True)
im = Image.open(t).convert('RGB'); os.remove(t)
a = np.asarray(im).astype(int); H, W = a.shape[:2]
m = nd.binary_opening((a.min(2) > 150) & (a.max(2) > 205) & (np.ptp(a, 2) < 75), iterations=4)
l, n = nd.label(m); k = 1 + int(np.argmax(nd.sum(m, l, range(1, n + 1)))); s = l == k
rows, cols = s.sum(1), s.sum(0)
y = np.where(rows > .8 * rows.max())[0]; x = np.where(cols > .8 * cols.max())[0]
r = dict(left=x[0] / W * 100, top=y[0] / H * 100, width=(x[-1] - x[0]) / W * 100, height=(y[-1] - y[0]) / H * 100)
r = {k: round(float(v), 2) for k, v in r.items()}
r['rgb'] = [int(v) for v in np.median(a[s], 0)]
q = '-p' if p else ''
json.dump(r, open(os.path.join(root, f'screen{q}.json'), 'w'))
im.resize((1080, 1920) if p else (1920, 1080), Image.LANCZOS).save(os.path.join(root, f'end{q}.webp'), quality=80, method=6)
print(d, q, r)
