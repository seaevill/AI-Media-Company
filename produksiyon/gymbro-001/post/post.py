"""Composite UI + synthesize audio + encode 'Need a Spot?' EP.1.

Usage: python3 post.py FRAMES_DIR OUT_DIR
FRAMES_DIR: output of blender/shots.py (360x640 PNG per shot, 15 fps).
All text is a deterministic overlay drawn here (no generated text). All sound is
synthesized here from sine/square/noise (no samples, no third-party audio).
"""
import math
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blender'))
from shots import TIMELINE  # noqa: E402  (bpy import inside shots is avoided below)

W, H = 360, 640
FPS_OUT = 30
SRC_FPS = 15
TOTAL = 33.2
SR = 44100
FONT_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FONT_M = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'

TL = dict(TIMELINE)
TL['S09A'] = (18.0, 1.3)


def A(shot, dt=0.0):
    return TL[shot][0] + dt
ORDER = sorted(TL, key=lambda k: TL[k][0])

# (start_time, speaker, text) — typewriter at CPS chars/sec
CPS = 40
LINES = [
    (A('S02', 0.25), 'SLAB', 'I have returned to the iron.', 'S02'),
    (A('S04B', 0.15), 'SLAB', 'The iron goes home.', 'S04B'),
    (A('S05', 0.4), 'SLAB', 'Need a spot?', 'S05'),
    (A('S05', 1.65), 'BUD', "Bro, it's five kilos.", 'S05'),
    (A('S06', 0.1), 'SLAB', 'Breathe, brother. I have you.', 'S06'),
    (A('S08', 0.1), 'SLAB', 'Need a spot?', 'S08'),
    (A('S08', 1.1), 'SCROLL', "I'm literally just sitting here, man.", 'S08'),
    (A('S09B', 0.05), 'SLAB', 'Four hours. That is real endurance.', 'S09B'),
    (A('S11', 0.5), 'SLAB', 'You there. Need a spot?', 'S11'),
    (A('S12', 0.0), 'SLAB', 'Then I stay until you put it down.', 'S12'),
]
PITCH = {'SLAB': 150, 'BUD': 330, 'SCROLL': 520}

_fonts = {}


def font(size, mono=False):
    k = (size, mono)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(FONT_M if mono else FONT_B, size)
    return _fonts[k]


def hexc(h, a=255):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def shot_at(t):
    cur = ORDER[0]
    for s in ORDER:
        if TL[s][0] <= t + 1e-9:
            cur = s
    return cur


def load_frame(frames_dir, shot, t_local):
    d = os.path.join(frames_dir, shot)
    n = len([f for f in os.listdir(d) if f.endswith('.png')])
    i = min(n, int(t_local * SRC_FPS) + 1)
    im = Image.open(os.path.join(d, f'{i:04d}.png')).convert('RGB')
    im = ImageEnhance.Brightness(im).enhance(1.32)
    im = ImageEnhance.Color(im).enhance(1.3)
    return im.convert('RGBA')


def text(d, xy, s, size, fill, anchor='la', mono=False, shadow=True):
    f = font(size, mono)
    if shadow:
        d.text((xy[0] + 1, xy[1] + 1), s, font=f, fill=(0, 0, 0, 255), anchor=anchor)
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def panel(d, box, top='#1B2A6B', bot='#0E1640', border='#F2F2F2'):
    x0, y0, x1, y1 = box
    c0, c1 = hexc(top), hexc(bot)
    for y in range(y0, y1):
        a = (y - y0) / max(1, y1 - y0 - 1)
        d.line([(x0, y), (x1, y)], fill=tuple(int(c0[i] + (c1[i] - c0[i]) * a) for i in range(3)) + (235,))
    d.rectangle(box, outline=hexc(border), width=2)


def dialogue(d, t):
    active = None
    for i, (t0, who, s, shot) in enumerate(LINES):
        nxt = LINES[i + 1][0] if i + 1 < len(LINES) else 99
        end = min(nxt, TL[shot][0] + TL[shot][1])
        if t0 <= t < end:
            active = (t0, who, s)
    if not active:
        return
    t0, who, s = active
    n = min(len(s), int((t - t0) * CPS) + 1)
    y0 = 396
    panel(d, (14, y0, W - 14, y0 + 82))
    d.rectangle((22, y0 - 13, 22 + 9 * len(who) + 14, y0 + 3), fill=hexc('#FFD23F'), outline=hexc('#111111'))
    text(d, (29, y0 - 12), who, 12, hexc('#111111'), shadow=False)
    # wrap
    words, lines, cur = s[:n].split(' '), [], ''
    for w_ in words:
        if len(cur) + len(w_) + 1 > 24:
            lines.append(cur)
            cur = w_
        else:
            cur = (cur + ' ' + w_).strip()
    lines.append(cur)
    for k, ln in enumerate(lines[:3]):
        text(d, (28, y0 + 14 + k * 21), ln, 17, hexc('#FFFFFF'))
    if n >= len(s) and int(t * 4) % 2 == 0:
        text(d, (W - 34, y0 + 60), '▼', 12, hexc('#FFD23F'))


HONOR = [(0, 0), (A('S04B', 0.4), 10), (A('S06', 1.1), 60), (A('S09B', 0.6), 100)]


def honor_val(t):
    v = 0
    for t0, val in HONOR:
        if t >= t0:
            v = val
    return v


def hud(d, t):
    v = honor_val(t)
    text(d, (14, 46), 'HONOR', 11, hexc('#F2B134'))
    d.rectangle((62, 47, 182, 57), fill=(0, 0, 0, 170), outline=hexc('#F2F2F2'))
    flash = v >= 100 and int(t * 8) % 2 == 0
    if v:
        d.rectangle((64, 49, 64 + int(116 * v / 100), 55), fill=hexc('#FFF6C2' if flash else '#F2B134'))
    if v >= 100:
        text(d, (188, 45), 'MAX', 11, hexc('#FF3B3B' if flash else '#FFD23F'))


def popup(d, t, t0, s, color='#FFD23F', y=200, dur=1.2, size=26):
    if t0 <= t < t0 + dur:
        rise = int((t - t0) * 18)
        text(d, (W // 2, y - rise), s, size, hexc(color), anchor='mm')


def banner(d, t, t0, s, y=86, dur=2.0, color='#FFFFFF', bg='#0E1640', size=13):
    if t0 <= t < t0 + dur:
        slide = min(1.0, (t - t0) / 0.2)
        x = int(-W + slide * W)
        f = font(size)
        tw = d.textlength(s, font=f)
        d.rectangle((x + 10, y - 3, x + 22 + tw, y + size + 5), fill=hexc(bg, 220), outline=hexc('#FFD23F'))
        text(d, (x + 16, y), s, size, hexc(color))


def ui_S01(d, t):
    text(d, (W // 2, 78), 'SAVE FILE: 2004', 15, hexc('#FFD23F'), anchor='mm')
    text(d, (W // 2, 102), 'SLAB CORRIGAN  LV 99', 19, hexc('#FFFFFF'), anchor='mm')
    stats = [('STRENGTH', 99), ('DISCIPLINE', 99), ('HAIR GEL', 87), ('SMARTPHONE', 0)]
    for i, (k, v) in enumerate(stats):
        y = 384 + i * 20
        red = k == 'SMARTPHONE'
        col = hexc('#FF3B3B') if red and int(t * 6) % 2 == 0 else hexc('#FFFFFF')
        text(d, (24, y), k, 13, col, mono=True)
        d.rectangle((150, y + 2, 290, y + 13), fill=(0, 0, 0, 160), outline=hexc('#AAB4FF'))
        if v:
            d.rectangle((152, y + 4, 152 + int(136 * v / 99), y + 11), fill=hexc('#7CFC00'))
        text(d, (300, y), f'{v:>2}', 13, col, mono=True)
    p = min(1.0, t / 1.4)
    text(d, (24, 470), 'LOADING 2026...', 13, hexc('#FFFFFF'), mono=True)
    d.rectangle((24, 488, W - 24, 500), outline=hexc('#FFFFFF'))
    d.rectangle((26, 490, 26 + int((W - 52) * p), 498), fill=hexc('#FFD23F'))
    text(d, (W - 24, 470), f'{int(p * 100)}%', 13, hexc('#FFFFFF'), anchor='ra', mono=True)


def phone_screen(im_inside=None, scroll=0.0, label=True):
    """Phone UI (S09A) — screen time app, drawn deterministically."""
    base = Image.new('RGBA', (W, H), hexc('#0B0B0F'))
    d = ImageDraw.Draw(base)
    d.rounded_rectangle((26, 30, W - 26, H - 30), 26, fill=hexc('#111318'), outline=hexc('#3A3F4B'), width=4)
    d.rounded_rectangle((40, 54, W - 40, H - 54), 14, fill=hexc('#F4F6FA'))
    text(d, (W // 2, 92), 'SCREEN TIME', 16, hexc('#6B7280'), anchor='mm', shadow=False)
    text(d, (W // 2, 130), 'TODAY', 13, hexc('#9CA3AF'), anchor='mm', shadow=False)
    text(d, (W // 2, 190), '4H 12M', 44, hexc('#111827'), anchor='mm', shadow=False)
    for i, hgt in enumerate((20, 35, 60, 90, 140, 175, 120)):
        x = 74 + i * 32
        d.rectangle((x, 400 - hgt, x + 18, 400), fill=hexc('#2563EB' if i == 5 else '#93C5FD'))
    text(d, (W // 2, 430), 'MOST USED: SCROLLING', 13, hexc('#374151'), anchor='mm', shadow=False)
    text(d, (W // 2, 456), 'PICKUPS: 211', 13, hexc('#374151'), anchor='mm', shadow=False)
    return base


def ui_S09A(base, t):
    im = phone_screen()
    k = 1.0 + 0.05 * t
    big = im.resize((int(W * k), int(H * k)), Image.NEAREST)
    x, y = (big.width - W) // 2, (big.height - H) // 2
    return big.crop((x, y, x + W, y + H))


def compose(frames_dir, t):
    shot = shot_at(t)
    t0, dur = TL[shot]
    tl = t - t0
    if shot == 'S09A':
        im = ui_S09A(None, tl)
    elif shot == 'S10':
        room = load_frame(frames_dir, 'S10', tl)
        if tl < 1.0:
            gym = load_frame(frames_dir, 'S08', 2.9)
            scr = Image.new('RGBA', (W, H), hexc('#0B0B0F'))
            sw = min(1.0, max(0.0, (tl - 0.15) / 0.35))
            inner = Image.new('RGBA', (W, H))
            inner.paste(gym, (0, int(-H * sw)))
            inner.paste(room, (0, int(H * (1 - sw))))
            k = 0.62 + 0.38 * min(1.0, max(0.0, (tl - 0.55) / 0.45))
            iw, ih = int(W * k), int(H * k)
            small = inner.resize((iw, ih), Image.NEAREST)
            dd = ImageDraw.Draw(scr)
            x0, y0 = (W - iw) // 2, (H - ih) // 2
            dd.rounded_rectangle((x0 - 10, y0 - 10, x0 + iw + 10, y0 + ih + 10), 22, fill=hexc('#111318'))
            scr.paste(small, (x0, y0))
            im = scr
        else:
            im = room
    else:
        im = load_frame(frames_dir, shot, tl)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    if shot == 'S01':
        ui_S01(d, tl)
    if shot in ('S03', 'S04A', 'S04B', 'S05', 'S06', 'S08', 'S09B'):
        hud(d, t)
    if shot == 'S02':
        banner(d, t, A('S02', 0.35), 'AREA: GYM  ·  YEAR 2026', dur=2.1)
    if shot == 'S03':
        banner(d, t, A('S03', 0.05), 'PHONES: 14   BARBELLS: 3', y=80, dur=1.5)
        banner(d, t, A('S03', 0.35), 'THE CODE: NO ONE LIFTS ALONE', y=108, dur=1.2, color='#FFD23F')
    if shot == 'S04A':
        banner(d, t, A('S04A', 0.05), 'SIDE QUEST: RE-RACK THE IRON', y=80, dur=1.0, color='#FFD23F')
    if shot == 'S04B':
        popup(d, t, A('S04B', 0.4), '+10 HONOR', y=170)
    if shot == 'S05':
        banner(d, t, A('S05', 0.05), 'NPC: BUD   LOAD: 5 KG', y=80, dur=2.9)
    if shot == 'S06':
        rep = min(9, 1 + int(tl * 3.2))
        text(d, (W // 2, 120), f'REP {rep}', 30, hexc('#FFFFFF'), anchor='mm')
        popup(d, t, A('S06', 1.1), '+50 HONOR', y=200)
    if shot == 'S08':
        banner(d, t, A('S08', 0.05), 'NPC: SCROLL   WEIGHT: 0 KG', y=80, dur=3.4)
        secs = 11 * 60 + 42 + int(tl)
        text(d, (W - 18, 112), f'REST TIMER {secs // 60}:{secs % 60:02d}', 12, hexc('#FF8A8A'), anchor='ra', mono=True)
    if shot == 'S09B':
        popup(d, t, A('S09B', 0.6), '+200 HONOR', y=200, dur=1.6, size=30)
    if shot == 'S10' and tl >= 1.0:
        secs = 3 * 3600 + 12 * 60 + 40 + int(tl - 1.0)
        banner(d, t, t0 + 1.0, f'NPC: YOU   REST TIMER {secs // 3600}:{(secs // 60) % 60:02d}:{secs % 60:02d}', y=90, dur=2.0)
    if shot == 'S11' and tl >= 1.6:
        panel(d, (210, 300, W - 18, 372))
        blink = int(t * 4) % 2 == 0
        sel = int((tl - 1.6) * 2.5) % 2
        for k, opt in enumerate(('YES', 'YES, SIR')):
            pre = '▸ ' if (k == sel and blink) else '  '
            text(d, (222, 310 + k * 28), pre + opt, 15, hexc('#FFFFFF'))
    if shot == 'S12':
        if tl < 0.5:
            panel(d, (210, 300, W - 18, 372))
            text(d, (222, 310), '▸ YES', 15, hexc('#FFD23F'))
            text(d, (222, 338), '  YES, SIR', 15, hexc('#FFFFFF'))
        else:
            secs = int(tl - 0.5) + 1
            text(d, (W // 2, 92), f'SPOTTING  00:00:{secs:02d}', 16, hexc('#FFFFFF'), anchor='mm', mono=True)
            red = int(t * 3) % 2 == 0
            text(d, (W // 2, 122), 'OBJECTIVE: PUT THE PHONE DOWN', 13, hexc('#FF3B3B' if red else '#FF8A8A'), anchor='mm')
    if shot == 'S13' and tl >= 1.1:
        d.rectangle((0, 250, W, 390), fill=(10, 14, 40, 230))
        text(d, (W // 2, 290), 'EP.1', 16, hexc('#FFD23F'), anchor='mm')
        text(d, (W // 2, 330), 'NEED A SPOT?', 30, hexc('#FFFFFF'), anchor='mm')
        text(d, (W // 2, 370), 'LOADING EP.2...', 14, hexc('#AAB4FF'), anchor='mm', mono=True)
    dialogue(d, t)
    out = Image.alpha_composite(im.convert('RGBA'), ov)
    return out.convert('RGB')


# ---------------- audio ----------------
def env(n, a=0.005, r=0.08):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def tone(f, dur, kind='sin', vol=0.3, decay=None):
    n = int(dur * SR)
    t = np.arange(n) / SR
    if kind == 'sq':
        w = np.sign(np.sin(2 * np.pi * f * t))
    elif kind == 'tri':
        w = 2 / np.pi * np.arcsin(np.sin(2 * np.pi * f * t))
    else:
        w = np.sin(2 * np.pi * f * t)
    if decay:
        w *= np.exp(-t / decay)
    return w * env(n, r=min(0.05, dur / 3)) * vol


def noise(dur, vol=0.2, decay=0.1, lp=0.0):
    n = int(dur * SR)
    x = np.random.default_rng(7).uniform(-1, 1, n)
    if lp:
        for i in range(1, n):
            x[i] = x[i - 1] * lp + x[i] * (1 - lp)
    return x * np.exp(-np.arange(n) / SR / decay) * vol


def mix(*xs):
    n = max(len(x) for x in xs)
    out = np.zeros(n)
    for x in xs:
        out[:len(x)] += x
    return out


def add(buf, t, x):
    i = int(t * SR)
    j = min(len(buf), i + len(x))
    if i < len(buf):
        buf[i:j] += x[:j - i]


def ding(buf, t, v=0.25):
    add(buf, t, tone(1318.5, 0.35, vol=v, decay=0.12) + tone(1975.5, 0.35, vol=v * 0.6, decay=0.08))


def audio(path):
    buf = np.zeros(int(TOTAL * SR) + SR)
    # S01: rising synth + loading ticks + kachunk
    n = int(2.0 * SR)
    tt = np.arange(n) / SR
    add(buf, 0, 0.12 * np.sign(np.sin(2 * np.pi * (55 + 40 * tt) * tt)) * env(n))
    for k in range(10):
        add(buf, 0.1 + k * 0.14, tone(880, 0.03, 'sq', 0.06))
    add(buf, 1.97, mix(noise(0.25, 0.35, 0.06), tone(60, 0.3, vol=0.5, decay=0.1)))
    # 2026 bass loop under gym shots, 100 bpm, ends at the swipe
    beat = 60 / 100
    t = 2.0
    k = 0
    while t < A('S10', 0.1) - 0.05:
        add(buf, t, mix(tone(50, 0.25, vol=0.45, decay=0.07), noise(0.05, 0.08, 0.01)))
        if k % 2 == 1:
            add(buf, t, noise(0.08, 0.06, 0.03))
        add(buf, t + beat / 2, tone([55, 55, 65.4, 49][k % 4], beat / 2, 'tri', 0.12))
        t += beat
        k += 1
    # dialogue blips
    for t0, who, s, shot in LINES:
        for i in range(0, len(s), 2):
            if s[i] != ' ':
                add(buf, t0 + i / CPS, tone(PITCH[who] * (1 + 0.04 * ((i // 2) % 3)), 0.035, 'sq', 0.07))
    # SFX (all relative to shot starts)
    add(buf, A('S04A'), tone(660, 0.08, 'sq', 0.06))                     # quest tick
    add(buf, A('S04B'), mix(noise(0.12, 0.25, 0.03), tone(2400, 0.15, vol=0.08, decay=0.05)))  # klink
    ding(buf, A('S04B', 0.4))
    for r in range(9):
        add(buf, A('S06') + r / 3.2, tone(1000, 0.02, 'sq', 0.05))
    ding(buf, A('S06', 1.1))
    for k, f in enumerate((523.3, 659.3, 784.0, 1046.5)):                  # fanfare
        add(buf, A('S09B', 0.6) + k * 0.11, tone(f, 0.22 if k < 3 else 0.5, 'sq', 0.08))
    ding(buf, A('S09B', 1.2), 0.2)
    sw = int(0.4 * SR)                                                     # swipe
    x = np.random.default_rng(3).uniform(-1, 1, sw)
    y = np.zeros(sw)
    for i in range(1, sw):
        a = 0.98 - 0.5 * i / sw
        y[i] = y[i - 1] * a + x[i] * (1 - a)
    add(buf, A('S10', 0.15), y * np.hanning(sw) * 0.6)
    add(buf, A('S10', 1.0), tone(60, TOTAL - A('S10', 1.0), vol=0.03))    # room hum after a beat of silence
    ding(buf, A('S11', 0.4), 0.3)                                         # Slab appears
    for k in range(6):
        add(buf, A('S11', 1.6) + k * 0.4, tone(1200, 0.02, 'sq', 0.04))  # cursor
    ding(buf, A('S12'), 0.25)
    for k in range(3):
        add(buf, A('S12', 0.5) + k, tone(900, 0.02, 'sq', 0.04))
    ding(buf, A('S13', 0.35), 0.22)                                        # smile
    add(buf, A('S13', 1.1), tone(392, 0.15, 'sq', 0.06))
    add(buf, A('S13', 1.25), tone(523.3, 0.5, 'sq', 0.06))
    buf = buf[:int(TOTAL * SR)]
    buf /= max(1e-6, np.abs(buf).max())
    buf = np.tanh(buf * 2.6) / np.tanh(2.6) * 0.70   # soft limiter: louder (VIU: -23 LUFS was low)
    pcm = (buf * 32767).astype(np.int16)
    with wave.open(path, 'w') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def main():
    frames_dir, out = sys.argv[1], sys.argv[2]
    comp = os.path.join(out, 'comp')
    os.makedirs(comp, exist_ok=True)
    n = int(TOTAL * FPS_OUT)
    for i in range(n):
        if os.path.exists(os.path.join(comp, f'{i + 1:05d}.png')) and os.environ.get('SKIP_COMP'):
            continue
        compose(frames_dir, i / FPS_OUT).save(os.path.join(comp, f'{i + 1:05d}.png'))
    wav = os.path.join(out, 'audio.wav')
    audio(wav)
    mp4 = os.path.join(out, 'need-a-spot-ep1.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS_OUT), '-i', os.path.join(comp, '%05d.png'),
                    '-i', wav, '-vf', 'scale=1080:1920:flags=neighbor', '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                    '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', mp4],
                   check=True)
    print(mp4)


if __name__ == '__main__':
    main()
