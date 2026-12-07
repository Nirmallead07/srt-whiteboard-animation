"""Read an .srt file and print its cues as a timing sheet for planning scenes.

Usage:
    python3 srt_cues.py voice.srt          # readable table
    python3 srt_cues.py voice.srt --json   # list of [start, end, text]

In render.py you can also do:
    from srt_cues import load
    cues = load("voice.srt")   # cues[i] = (start, end, text)
"""
import json, re, sys


def _t(s):
    h, m, rest = s.strip().split(":"); sec, ms = re.split("[,.]", rest)
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000


def load(path):
    blocks = re.split(r"\n\s*\n", open(path, encoding="utf-8-sig").read().strip())
    cues = []
    for b in blocks:
        lines = [l for l in b.splitlines() if l.strip()]
        k = next((i for i, l in enumerate(lines) if "-->" in l), None)
        if k is None: continue
        a, b2 = lines[k].split("-->")
        cues.append((_t(a), _t(b2), " ".join(lines[k + 1:])))
    return cues


if __name__ == "__main__":
    cues = load(sys.argv[1])
    if "--json" in sys.argv:
        print(json.dumps(cues, indent=1))
    else:
        for i, (a, b, t) in enumerate(cues):
            print(f"{i:3d} {a:7.2f}-{b:7.2f}  {t}")
