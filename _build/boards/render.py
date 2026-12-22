"""Render the Bitlane identity pages: python3 render.py <bitlane-website/public> <desktop shot> <phone shot>"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter
here = os.path.dirname(os.path.abspath(__file__)); pub, desk, ph = map(os.path.abspath, sys.argv[1:4]); out = os.path.join(here, '../../media/cases/design')
tmp = os.path.join(here, 'tmp'); os.makedirs(tmp, exist_ok=True)
# the truck letter on its own: keep only the red, enlarge it and sharpen the edge so it stays crisp when it is huge
a = np.asarray(Image.open(pub + '/images/logo-icon2.webp').convert('RGB')).astype(float); m = np.clip((255 - a[..., 1]) / (255 - 68), 0, 1)
m = Image.fromarray((m * 255).astype('uint8')); m = m.resize((m.width * 8, m.height * 8), Image.BICUBIC).filter(ImageFilter.GaussianBlur(7)); m = m.point(lambda v: max(0, min(255, int((v - 118) * 14 + 128)))); m = m.crop(m.getbbox())
ic = Image.new('RGBA', m.size, (254, 68, 54, 0)); ic.putalpha(m); ic.save(tmp + '/icon.png')
for n, p in (('desk', desk), ('phone', ph)): Image.open(p).convert('RGB').save(f'{tmp}/{n}.png')
s = open(here + '/bitlane.html').read().replace('PUB', 'file://' + pub).replace('ICON', f'file://{tmp}/icon.png').replace('DESK', f'file://{tmp}/desk.png').replace('PHONE', f'file://{tmp}/phone.png'); open(tmp + '/b.html', 'w').write(s)
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1600,height:900},deviceScaleFactor:1.25});await p.goto('file://%s/b.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);for(const i of ['b1','b2','b3','b4','b5','b6','b7','b8','m'])await (await p.$('#'+i)).screenshot({path:'%s/'+i+'.png'});await b.close()})()" % (tmp, tmp)
subprocess.run(['node', '-e', js], check=True, env=dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()))
for i in range(1, 9): Image.open(f'{tmp}/b{i}.png').convert('RGB').resize((1800, 1012), Image.LANCZOS).save(f'{out}/bitlane-{i}.webp', quality=84, method=6)
Image.open(tmp + '/m.png').convert('RGB').resize((1200, 900), Image.LANCZOS).save(out + '/mark-bitlane.webp', quality=86, method=6)
