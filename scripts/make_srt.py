"""Make an .srt subtitle file from a voice recording.

Usage:
    python3 make_srt.py voice.mp3 out.srt [script.txt]

With script.txt, the script's own sentences become the subtitle lines and are
aligned to the pauses in the recording (most accurate text).
Without it, pocketsphinx (offline) guesses the words for each spoken chunk.
Always read the result and correct any wrong words before animating.
"""
import json, re, subprocess, sys, wave


def regions(mp3, wav):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", "16000", wav], check=True)
    err = subprocess.run(["ffmpeg", "-i", mp3, "-af", "silencedetect=n=-38dB:d=0.35", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    w = wave.open(wav, "rb"); D = w.getnframes() / 16000
    regs, last = [], 0.0
    for k, v in re.findall(r"silence_(start|end): ([0-9.]+)", err):
        v = float(v)
        if k == "start":
            if v - last > 0.2: regs.append((last, v))
        else:
            last = v
    if D - last > 0.2: regs.append((last, D))
    return regs, D


def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def phrases(text):
    text = re.sub(r"\s+", " ", text.replace("—", ", ")).strip()
    parts = re.split(r"(?<=[.?!:])\s+", text)
    out = []
    for p in parts:
        if len(p.split()) > 14 and "," in p:  # long sentence: split at commas
            out += [q.strip() for q in re.split(r"(?<=,)\s+", p) if q.strip()]
        elif p.strip():
            out.append(p.strip())
    return out


def asr_words(wav, regs, D):
    """Word-level timings from pocketsphinx: list of (word, start, end)."""
    from pocketsphinx import Decoder
    w = wave.open(wav, "rb"); data = w.readframes(w.getnframes())
    d = Decoder(samprate=16000, loglevel="FATAL"); out = []
    for a, b in regs:
        a0 = max(0, a - 0.15)
        pcm = data[int(a0 * 16000) * 2:int(min(b + 0.2, D - 0.01) * 16000) * 2]
        d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
        for sg in d.seg():
            wd = re.sub(r"\(\d+\)$", "", sg.word)
            if wd.startswith("<") or wd.startswith("[") or not wd: continue
            out.append((wd.lower(), a0 + sg.start_frame / 100.0, a0 + sg.end_frame / 100.0))
    return out


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())


def align(phr, regs, hw):
    """Match script words to recognised words (difflib), then read each
    phrase's start and end from the matched timings, interpolating gaps."""
    import difflib
    toks, owner = [], []
    for i, p in enumerate(phr):
        for w in p.split():
            if norm(w): toks.append(norm(w)); owner.append(i)
    sm = difflib.SequenceMatcher(None, toks, [w for w, _, _ in hw], autojunk=False)
    anc = {}
    for m in sm.get_matching_blocks():
        for k in range(m.size):
            anc[m.a + k] = (hw[m.b + k][1], hw[m.b + k][2])
    t0 = regs[0][0]; t1 = regs[-1][1]
    keys = sorted(anc)
    pts = [(-1, t0, t0)] + [(k, anc[k][0], anc[k][1]) for k in keys] + [(len(toks), t1, t1)]
    times = []
    j = 0
    for k in range(len(toks)):
        if k in anc: times.append(anc[k]); continue
        while pts[j + 1][0] < k: j += 1
        (ka, _, ea), (kb, sb, _) = pts[j], pts[j + 1]
        f0 = (k - ka) / float(kb - ka); f1 = (k + 1 - ka) / float(kb - ka)
        times.append((ea + (sb - ea) * f0, ea + (sb - ea) * f1))
    ends = [r[1] for r in regs]; starts = [r[0] for r in regs]
    cues, prev = [], t0
    for i, p in enumerate(phr):
        idx = [k for k, o in enumerate(owner) if o == i]
        if not idx: continue
        s0 = max(prev, times[idx[0]][0]); e0 = max(s0 + 0.3, times[idx[-1]][1])
        ns = min(starts, key=lambda x: abs(x - s0)); ne = min(ends, key=lambda x: abs(x - e0))
        if abs(ns - s0) < 0.35 and ns >= prev: s0 = ns
        if abs(ne - e0) < 0.35 and ne > s0: e0 = ne
        cues.append((s0, e0, p)); prev = e0
    return cues


def main():
    mp3, out = sys.argv[1], sys.argv[2]
    wav = out.rsplit(".", 1)[0] + "_16k.wav"
    regs, D = regions(mp3, wav)
    if len(sys.argv) > 3:
        phr = phrases(open(sys.argv[3], encoding="utf-8").read())
        cues = align(phr, regs, asr_words(wav, regs, D))
    else:
        hw = asr_words(wav, regs, D); cues = []
        for a, b in regs:
            ws = [w for w, s0, e0 in hw if a - 0.2 <= s0 < b + 0.1]
            cues.append((a, b, " ".join(ws) or "..."))
    with open(out, "w", encoding="utf-8") as f:
        for i, (a, b, t) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n")
    json.dump(regs, open(out.rsplit(".", 1)[0] + "_pauses.json", "w"))
    print(f"duration {D:.2f}s, {len(cues)} cues -> {out}")


if __name__ == "__main__":
    main()
