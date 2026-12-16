"""Draw a golden retriever denying everything on an exploded sofa cushion."""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, rgb)


def disc(cx, cy, r, rgb):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                put(x, y, rgb)


def ellipse(cx, cy, rx, ry, rgb, tilt=0.0):
    ct, st = math.cos(tilt), math.sin(tilt)
    for y in range(cy - ry - rx, cy + ry + rx + 1):
        for x in range(cx - rx - ry, cx + rx + ry + 1):
            dx, dy = x - cx, y - cy
            u = dx * ct + dy * st
            v = -dx * st + dy * ct
            if (u / rx) ** 2 + (v / ry) ** 2 <= 1.0:
                put(x, y, rgb)


def line(x0, y0, x1, y1, rgb, wdt=10):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        disc(int(x0 + (x1 - x0) * s / steps), int(y0 + (y1 - y0) * s / steps), wdt // 2, rgb)


def save(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 6))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)




def scene():
    rect(0, 0, W, 760, (238, 228, 210))          # living room wall
    rect(0, 760, W, H, (170, 125, 85))           # floor
    rect(110, 110, 330, 330, (250, 246, 238))    # picture frame
    rect(140, 140, 300, 300, (170, 205, 225))
    disc(220, 215, 42, (255, 214, 90))
    # sofa
    rect(120, 470, 904, 700, (96, 130, 160))
    rect(90, 560, 230, 830, (82, 114, 144))
    rect(794, 560, 934, 830, (82, 114, 144))
    rect(200, 660, 824, 830, (110, 146, 178))
    line(512, 480, 512, 660, (82, 114, 144), 10)
    # exploded cushion: burst seam and fluff drifts
    ellipse(512, 700, 250, 95, (250, 250, 248))
    for cx, cy, r in [(300, 640, 55), (420, 600, 48), (620, 595, 52), (730, 645, 58),
                      (240, 730, 50), (790, 740, 54), (360, 800, 62), (680, 810, 66),
                      (512, 860, 78), (180, 880, 48), (850, 885, 50), (450, 520, 34),
                      (590, 515, 30), (512, 470, 26)]:
        disc(cx, cy, r, (255, 255, 252))
    line(330, 700, 470, 665, (200, 200, 205), 8)
    line(700, 700, 560, 665, (200, 200, 205), 8)
    # golden retriever planted in the middle, utterly calm
    ellipse(512, 640, 150, 130, (222, 170, 92))
    ellipse(512, 700, 105, 85, (238, 195, 125))
    disc(512, 445, 105, (232, 182, 102))
    ellipse(415, 460, 42, 95, (198, 142, 70), tilt=0.25)   # ears
    ellipse(609, 460, 42, 95, (198, 142, 70), tilt=-0.25)
    ellipse(512, 500, 58, 42, (248, 220, 170))             # muzzle
    ellipse(512, 478, 24, 16, (55, 42, 38))                # nose
    ellipse(512, 530, 34, 11, (120, 85, 60))               # innocent mouth
    ellipse(512, 522, 34, 8, (248, 220, 170))              # flattened into a denial
    disc(468, 432, 14, (45, 36, 30))
    disc(556, 432, 14, (45, 36, 30))
    disc(473, 427, 5, (255, 255, 255))
    disc(561, 427, 5, (255, 255, 255))
    line(440, 400, 492, 392, (198, 142, 70), 10)           # raised brows
    line(532, 392, 584, 400, (198, 142, 70), 10)
    rect(452, 535, 572, 568, (200, 70, 70))                # collar
    disc(512, 578, 16, (240, 200, 80))
    ellipse(420, 760, 62, 30, (222, 170, 92))              # paws in fluff
    ellipse(604, 760, 62, 30, (222, 170, 92))
    # fluff on the dog: the evidence
    for cx, cy, r in [(512, 355, 30), (440, 560, 26), (600, 545, 24), (512, 610, 28)]:
        disc(cx, cy, r, (255, 255, 252))


if __name__ == "__main__":
    scene()
    os.makedirs("/output", exist_ok=True)
    save("/output/entry.png")
