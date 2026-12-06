import json, math, os, random, struct, wave
from pathlib import Path

RATE = 22050
OUT = Path("public/audio")
OUT.mkdir(parents=True, exist_ok=True)

def save_wav(path, samples):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
        chunk = bytearray()
        for x in samples:
            x = max(-1.0, min(1.0, x))
            chunk.extend(struct.pack("<h", int(x * 32767)))
        w.writeframes(chunk)

def music_bed(seconds=8.0):
    n = int(RATE * seconds)
    # A quiet, loopable electronic bed: warm chords and a soft repeating pluck.
    chords = [(130.81,164.81,196.00),(110.00,130.81,164.81),(87.31,110.00,130.81),(98.00,123.47,146.83)]
    result = []
    for i in range(n):
        t = i / RATE
        bar = int(t / 2) % 4
        local = t % 2
        fade = min(1.0, t / .25, (seconds - t) / .25)
        pad = sum(math.sin(2*math.pi*hz*t) for hz in chords[bar]) / 3
        beat = (t * 2.0) % 1.0
        env = math.exp(-beat * 8) * (0.5 + 0.5 * math.cos(2*math.pi*beat))
        note = chords[bar][int(local * 2) % 3] * 2
        pluck = math.sin(2*math.pi*note*t) * env
        result.append((pad * .075 + pluck * .025) * fade)
    return result

def effect(kind, duration=.62, seed=0):
    random.seed(seed)
    n = int(RATE * duration)
    out = []
    for i in range(n):
        t = i / RATE
        p = i / max(1, n-1)
        env = (1-p) ** (2 if kind != "whoosh" else .7)
        noise = random.uniform(-1,1)
        if kind == "coin":
            freq = 1250 - 650*p
            v = math.sin(2*math.pi*freq*t) * .55 + math.sin(2*math.pi*freq*2.01*t) * .18
        elif kind == "chime":
            v = sum(math.sin(2*math.pi*f*t) for f in (660, 830, 990)) / 3
        elif kind == "whoosh":
            v = noise * .55 + math.sin(2*math.pi*(180+700*p)*t) * .3
        elif kind == "paper":
            v = noise * .45 + math.sin(2*math.pi*(220-90*p)*t) * .3
        elif kind == "impact":
            v = noise * .35 + math.sin(2*math.pi*(95-55*p)*t) * .65
        else:
            v = math.sin(2*math.pi*(420+240*p)*t) * .45 + noise * .12
        out.append(v * env * .38)
    return out

props_path = Path("public/video-props.json")
props = json.loads(props_path.read_text(encoding="utf-8"))
scenes = props.get("scenes", [])
save_wav(OUT / "music-bed.wav", music_bed())
for i, scene in enumerate(scenes):
    caption = scene.get("caption", "").lower()
    if any(k in caption for k in ("uang","koin","gaji","belanja","harga","biaya")):
        kind = "coin"
    elif any(k in caption for k in ("rugi","utang","bocor","hilang","bahaya","masalah")):
        kind = "impact"
    elif any(k in caption for k in ("berhasil","solusi","untung","tumbuh","kesimpulan")):
        kind = "chime"
    elif i == 0:
        kind = "whoosh"
    else:
        kind = "paper"
    save_wav(OUT / f"sfx-{i}.wav", effect(kind, seed=i+11))
print(f"Audio engine: musik loop + {len(scenes)} efek suara dibuat.")
