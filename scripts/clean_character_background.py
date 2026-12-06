#!/usr/bin/env python3
"""Conservative background cleanup for a single OTAK DUIT sprite test.

Only removes border-connected pixels similar to the sampled corner background.
Original files are never modified. This first pass is intended for simple,
flat-background components; complex character sprites require manual review.
"""
from collections import deque
from pathlib import Path
from PIL import Image
import argparse
import math

def distance(a, b):
    return math.sqrt(sum((int(a[i]) - int(b[i])) ** 2 for i in range(3)))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--tolerance", type=float, default=38.0)
    args = parser.parse_args()

    src = Image.open(args.input).convert("RGBA")
    pixels = src.load()
    w, h = src.size
    corners = [pixels[0,0][:3], pixels[w-1,0][:3], pixels[0,h-1][:3], pixels[w-1,h-1][:3]]
    bg = tuple(round(sum(c[i] for c in corners) / 4) for i in range(3))

    seen = bytearray(w*h)
    q = deque()
    def add(x, y):
        idx = y*w+x
        if not seen[idx] and distance(pixels[x,y][:3], bg) <= args.tolerance:
            seen[idx] = 1
            q.append((x,y))
    for x in range(w):
        add(x,0); add(x,h-1)
    for y in range(h):
        add(0,y); add(w-1,y)

    while q:
        x,y = q.popleft()
        for nx,ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if 0 <= nx < w and 0 <= ny < h:
                add(nx,ny)

    removed = sum(seen)
    ratio = removed/(w*h)
    if ratio < 0.03:
        raise SystemExit(f"ABORT: only {ratio:.1%} border background detected; inspect corners/tolerance.")
    if ratio > 0.85:
        raise SystemExit(f"ABORT: {ratio:.1%} would be removed; refusing unsafe output.")

    out = Image.new("RGBA", src.size)
    out_pixels = out.load()
    for y in range(h):
        for x in range(w):
            r,g,b,a = pixels[x,y]
            if seen[y*w+x]:
                out_pixels[x,y] = (r,g,b,0)
            else:
                # Keep foreground and original antialiasing untouched in this conservative test.
                out_pixels[x,y] = (r,g,b,a)

    dest = Path(args.output)
    dest.parent.mkdir(parents=True, exist_ok=True)
    out.save(dest)
    check = Image.open(dest).convert("RGBA")
    alpha = check.getchannel("A")
    transparent = sum(1 for v in alpha.getdata() if v == 0)
    print(f"INPUT={args.input} SIZE={w}x{h} REMOVED={removed} ({ratio:.1%}) TRANSPARENT={transparent} OUTPUT={dest}")

if __name__ == "__main__":
    main()
