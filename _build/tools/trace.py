"""Turns the three logos into outlines that the browser can push into real 3D clay letters: python tools/trace.py (from _build) -> media/clay/marks.json"""
import json, os
import cv2, numpy as np
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
D = os.path.join(R, 'media/cases/design')


def shapes(mask, eps):
    up = cv2.resize(mask, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)
    up = (cv2.GaussianBlur(up, (0, 0), 2) > 127).astype(np.uint8)
    cs, h = cv2.findContours(up, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    out = []
    for i, c in enumerate(cs):
        if h[0][i][3] >= 0 or cv2.contourArea(c) < 260:
            continue
        pts = lambda c: [round(float(v) / 4, 2) for v in cv2.approxPolyDP(c, eps, True).reshape(-1)]
        holes, k = [], h[0][i][2]
        while k >= 0:
            if cv2.contourArea(cs[k]) > 160:
                holes.append(pts(cs[k]))
            k = h[0][k][0]
        out.append([pts(c)] + holes)
    return out


def load(n):
    return cv2.imread(os.path.join(D, f'mark-{n}.webp')).astype(np.int16)


a = load('aura'); b = load('bitlane'); j = load('joel')
B, G, Rr = (b[..., k] for k in range(3)); JB, JG, JR = (j[..., k] for k in range(3))
u8 = lambda m: np.clip(m, 0, 255).astype(np.uint8)
marks = {
    'aura': [['#f6f0e9', shapes(u8(a.max(2)), 2.2)]],
    'bitlane': [['#fe4436', shapes(u8((Rr - B) * 1.25), 2.2)], ['#ffffff', shapes(u8((np.minimum(B, G) - 60) * 1.5), 2.2)]],
    'joel': [['#ffa52e', shapes(u8((JR - JB) * 1.35), 2.2)], ['#15202b', shapes(u8((190 - j.max(2)) * 1.8), 1.8)]],
}
out = {}
for k, parts in marks.items():
    xs = [v for _, ss in parts for s in ss for v in s[0][::2]]; ys = [v for _, ss in parts for s in ss for v in s[0][1::2]]
    out[k] = dict(b=[min(xs), min(ys), max(xs), max(ys)], p=parts)
    print(k, out[k]['b'], [len(ss) for _, ss in parts], sum(len(c) // 2 for _, ss in parts for s in ss for c in s), 'points')
json.dump(out, open(os.path.join(R, 'media/clay/marks.json'), 'w'), separators=(',', ':'))
