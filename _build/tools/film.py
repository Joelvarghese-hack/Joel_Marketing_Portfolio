"""Pack a clip or a set of rendered frames as scroll frames: python3 tools/film.py clip.mp4 media/skills/ux-web/fly 66 [quality]
Writes <out>.a.js (every fourth frame, loads first), <out>.b.js (the rest) and <out>.json (frame count)."""
import base64, glob, json, os, subprocess, sys, tempfile
src, out, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
q = sys.argv[4] if len(sys.argv) > 4 else '58'
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
t = tempfile.mkdtemp()
if '*' in src:      # finished frames, for example 'studio/d_*.png'
    files = sorted(glob.glob(src))
    total = len(files)
    for i, f in enumerate(files):
        os.symlink(os.path.abspath(f), f'{t}/{i + 1:04d}.png')
else:
    info = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames,width,height', '-of', 'json', src], capture_output=True, text=True).stdout)['streams'][0]
    total, tall = int(info['nb_read_frames']), int(info['height']) > int(info['width'])
    size = '720:1280' if tall else '1280:720'
    subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'scale={size}:force_original_aspect_ratio=increase:flags=lanczos,crop={size}', '-fps_mode', 'passthrough', f'{t}/%04d.png'], check=True)
pick = [round(i * (total - 1) / (n - 1)) + 1 for i in range(n)]
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
list(ThreadPoolExecutor(8).map(lambda x: Image.open(f'{t}/{x[1]:04d}.png').convert('RGB').save(f'{t}/{x[0]}.webp', quality=int(q), method=5), enumerate(pick)))
b = [base64.b64encode(open(f'{t}/{i}.webp', 'rb').read()).decode() for i in range(n)]
for part, idx in (('a', [i for i in range(n) if i % 4 == 0 or i == n - 1]), ('b', [i for i in range(n) if i % 4 and i != n - 1])):
    open(os.path.join(root, f'{out}.{part}.js'), 'w').write(f'JVF({json.dumps(out)},{json.dumps(idx)},{json.dumps([b[i] for i in idx])});')
json.dump({'n': n}, open(os.path.join(root, out + '.json'), 'w'))
print(out, n, 'frames', [os.path.getsize(os.path.join(root, f'{out}.{p}.js')) // 1024 for p in 'ab'], 'KB')
