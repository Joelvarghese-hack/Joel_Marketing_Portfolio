"""Showreel for the About page tablet: real project work only. 1280x800 (desktop) and 640x400 (phones)."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # repo root
M = f'{R}/media/cases'
import tempfile
W = os.path.join(tempfile.gettempdir(), 'jv-reel-work')  # scratch frames, safe to delete
os.makedirs(W, exist_ok=True)
FPS = 30
T = 0.5  # crossfade


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(' '.join(cmd)[:400]); print(r.stderr[-1500:]); sys.exit(1)


# ---------- stills: case thumbnails (and the end card) with a slow push-in
def still(name, png, dur, zoom=0.045, drift=0):
    n = round(dur * FPS)
    big = f'{W}/{name}_big.png'
    Image.open(png).convert('RGB').resize((3200, 2000), Image.LANCZOS).save(big)
    x = f"iw/2-(iw/zoom/2)+{drift}*on/{n}"
    run(['ffmpeg', '-v', 'error', '-y', '-i', big, '-vf',
         f"zoompan=z='1+{zoom}*on/{n}':x='{x}':y='ih/2-(ih/zoom/2)':d={n}:s=1280x800:fps={FPS},format=yuv420p",
         '-frames:v', str(n), '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', f'{W}/{name}.mp4'])
    return f'{W}/{name}.mp4', dur


# ---------- composed scenes: real clips in rounded frames on a soft-shadow plate
def plate(name, bg, boxes, radius, caption, cap_color):
    im = Image.new('RGB', (1280, 800), bg)
    sh = Image.new('L', (1280, 800), 0)
    d = ImageDraw.Draw(sh)
    for (x, y, w, h) in boxes:
        d.rounded_rectangle((x + 6, y + 22, x + w - 6, y + h + 18), radius, fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(26))
    im.paste(Image.new('RGB', (1280, 800), '#0b0a09'), (0, 0), sh)
    if caption:
        from PIL import ImageFont
        f = None
        for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf']:
            if os.path.exists(p):
                f = ImageFont.truetype(p, 15); break
        ImageDraw.Draw(im).text((640, 762), caption, font=f, fill=cap_color, anchor='ms')
    im.save(f'{W}/{name}_bg.png')
    for k, (x, y, w, h) in enumerate(boxes):
        m = Image.new('L', (w, h), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius, fill=255)
        m.save(f'{W}/{name}_m{k}.png')


def composed(name, clips, boxes, dur, bg, radius, caption, cap_color):
    """clips: [(path, start)] placed into boxes [(x, y, w, h)]"""
    plate(name, bg, boxes, radius, caption, cap_color)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-t', str(dur), '-i', f'{W}/{name}_bg.png']
    for (p, s) in clips:
        cmd += ['-ss', str(s), '-t', str(dur), '-i', p]
    for k in range(len(clips)):
        cmd += ['-loop', '1', '-framerate', str(FPS), '-t', str(dur), '-i', f'{W}/{name}_m{k}.png']
    n = len(clips)
    fc = []
    last = '0:v'
    for k, (x, y, w, h) in enumerate(boxes):
        fc.append(f'[{1+k}:v]fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},format=yuva420p[v{k}]')
        fc.append(f'[{1+n+k}:v]format=gray,scale={w}:{h}[m{k}]')
        fc.append(f'[v{k}][m{k}]alphamerge[a{k}]')
        fc.append(f'[{last}][a{k}]overlay={x}:{y}:shortest=1[o{k}]')
        last = f'o{k}'
    fc.append(f'[{last}]format=yuv420p[out]')
    cmd += ['-filter_complex', ';'.join(fc), '-map', '[out]', '-frames:v', str(round(dur * FPS)),
            '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-an', f'{W}/{name}.mp4']
    run(cmd)
    return f'{W}/{name}.mp4', dur


# ---------- end card: the j*el wordmark, rendered by the browser with the site's fonts
sys.path.insert(0, f'{R}/_build')
import b_core  # noqa: E402
end_html = f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@800&family=Space+Mono:wght@700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1600px;height:1000px}}
body{{background:radial-gradient(90% 80% at 50% 40%,#fbf8f1,#efe9dc);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;color:#161513}}
.logo{{font:800 190px/1 Archivo,Arial,sans-serif;letter-spacing:-.04em;display:flex;align-items:center}}
.logo svg{{width:.86em;height:.86em;margin:0 .024em -.008em .0125em}}
p{{font:700 19px/1 "Space Mono",monospace;letter-spacing:.2em;text-transform:uppercase;color:#6f685c}}
p b{{color:#d9481c;font-weight:700}}</style></head>
<body><div class="logo">{b_core.wordmark()}</div><p>Marketing <b>&amp;</b> UX · Kingston, Ontario</p></body></html>'''
open(f'{W}/end.html', 'w').write(end_html)
open(f'{W}/end.js', 'w').write('''const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 2 });
await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await p.screenshot({ path: process.argv[3] }); await b.close(); })();''')
run(['node', f'{W}/end.js', f'{W}/end.html', f'{W}/end.png'])

# ---------- the cut: alternate dark, colour and light so every scene reads against the last
scenes = [
    still('s01_aura', f'{M}/aura/thumb.webp', 2.5, drift=-40),
    still('s02_sandy', f'{M}/sandy-pines/thumb.webp', 2.4, drift=40),
    still('s03_bitlane', f'{M}/bitlane/thumb.webp', 2.4, drift=-40),
    still('s04_city', f'{M}/kingston/thumb.webp', 2.4, drift=40),
    composed('s05_reels', [(f'{M}/aura/reel-brand.mp4', 0.6), (f'{M}/aura/reel-couples.mp4', 11.6)],
             [(236, 46, 380, 676), (664, 46, 380, 676)], 3.2, '#1b1916', 30, 'AURA FILMS · SILENT REELS', '#a39b8c'),
    still('s06_kasador', f'{M}/kasador/thumb.webp', 2.4, drift=-40),
    still('s07_impact', f'{M}/impact/thumb.webp', 2.4, drift=40),
    still('s08_transit', f'{M}/transit/thumb.webp', 2.4, drift=-40),
    composed('s09_coolberg', [(f'{M}/alchemist/coolberg-xmas.mp4', 3.0), (f'{M}/alchemist/coolberg-zero.mp4', 0.8)],
             [(108, 112, 516, 516), (656, 112, 516, 516)], 3.2, '#f1ece2', 26, 'COOLBERG · DIGITAL PITCH AT ALCHEMIST', '#6f685c'),
    still('s10_alchemist', f'{M}/alchemist/thumb.webp', 2.4, drift=40),
    still('s11_end', f'{W}/end.png', 2.8, zoom=0.03),
]
trans = ['smoothleft', 'fade', 'smoothleft', 'fade', 'smoothleft', 'fade', 'smoothleft', 'fade', 'smoothleft', 'fade']

cmd = ['ffmpeg', '-v', 'error', '-y']
for p, _ in scenes:
    cmd += ['-i', p]
fc, L, last = [], scenes[0][1], '0:v'
for i in range(1, len(scenes)):
    off = L - T
    fc.append(f'[{last}][{i}:v]xfade=transition={trans[i-1]}:duration={T}:offset={off:.3f}[x{i}]')
    last = f'x{i}'
    L = L + scenes[i][1] - T
fc.append(f'[{last}]split=2[big][sm]')
fc.append('[sm]scale=640:400:flags=lanczos[small]')
out = f'{R}/media/about'
cmd += ['-filter_complex', ';'.join(fc),
        '-map', '[big]', '-c:v', 'libx264', '-profile:v', 'high', '-crf', '27', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', f'{out}/showreel.mp4',
        '-map', '[small]', '-c:v', 'libx264', '-profile:v', 'high', '-crf', '28', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', f'{out}/showreel-640.mp4']
run(cmd)
run(['ffmpeg', '-v', 'error', '-y', '-i', f'{out}/showreel.mp4', '-frames:v', '1', f'{W}/poster.png'])
Image.open(f'{W}/poster.png').convert('RGB').save(f'{out}/showreel.webp', quality=80, method=6)
for f in ['showreel.mp4', 'showreel-640.mp4', 'showreel.webp']:
    print(f, round(os.path.getsize(f'{out}/{f}') / 1024), 'KB')
print('length', round(L, 2), 's')
