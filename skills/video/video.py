#!/usr/bin/env python3
"""YouTube videosunu Gemini API ilə təhlil edir (görüntü + səs).

İstifadə: video.py URL ["sual"] [--start MM:SS] [--end MM:SS] [--fresh]
Açar macOS Keychain-dən (gemini-api-key) oxunur və yalnız Google-a göndərilir.
"auto/agentic" rejimi və vaxt aralığı fikri: github.com/bradautomates/claude-video (MIT).
"""
import argparse, getpass, hashlib, json, os, re, subprocess, sys, time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API = "https://generativelanguage.googleapis.com/v1beta/interactions"
# Sıra ilə yoxlanır: limit (429), yüklənmə (5xx), tapılmama (404) və ya vaxt bitməsində növbəti modelə keçir.
MODELS = ["gemini-helium", "gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite"]
BUDGET = 560  # bütün cəhdlər üçün ümumi vaxt, saniyə
CACHE = os.path.expanduser("~/.cache/claude-video-az")
YT = re.compile(r"^https?://(?:(?:www\.|m\.)?youtube\.com/(?:watch\?(?:\S*&)?v=|shorts/|live/)|youtu\.be/)([\w-]{11})(?![\w-])")
DEFAULT = "Summarize the video chronologically: what is said, what is shown, and any on-screen text or code."
RULES = ("\n\nGive an MM:SS timestamp for each specific claim. Separate what is said from what is only shown. "
         "If something is not in the video, say so instead of guessing. Paraphrase; do not transcribe verbatim.")

def seconds(value):
    if not re.fullmatch(r"\d+(:[0-5]?\d){0,2}", value):
        raise argparse.ArgumentTypeError("vaxt SS, MM:SS və ya HH:MM:SS olmalıdır")
    total = 0
    for part in value.split(":"):
        total = total * 60 + int(part)
    return total

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url"); ap.add_argument("question", nargs="*")
    ap.add_argument("--start", type=seconds); ap.add_argument("--end", type=seconds)
    ap.add_argument("--fresh", action="store_true", help="yaddaşdakı cavabı işlətmə")
    a = ap.parse_args()
    m = YT.match(a.url)
    if not m:
        sys.exit("ALINMADI: açıq YouTube linki lazımdır.")
    if a.start is not None and a.end is not None and a.end <= a.start:
        sys.exit("ALINMADI: --end --start-dan böyük olmalıdır.")
    uri = "https://www.youtube.com/watch?v=" + m.group(1)
    question = " ".join(a.question).strip() or DEFAULT

    name = hashlib.sha256(json.dumps([uri, question, a.start, a.end, RULES]).encode()).hexdigest()[:24]
    path = os.path.join(CACHE, "%s-%s.txt" % (m.group(1), name))
    if not a.fresh and os.path.isfile(path):
        print("YADDAŞDAN (yeni sorğu göndərilmədi)")
        with open(path, encoding="utf-8") as f:
            print(f.read())
        return

    p = subprocess.run(["security", "find-generic-password", "-a", getpass.getuser(), "-s", "gemini-api-key", "-w"],
                       capture_output=True, text=True)
    key = p.stdout.strip()
    if not re.fullmatch(r"[A-Za-z0-9._-]{30,200}", key):
        sys.exit("ALINMADI: Keychain-də düzgün gemini-api-key yoxdur.")

    if a.start is None and a.end is None:
        processing = "auto"  # uzun videoda yalnız lazım olan hissələrə baxır, token qənaəti
    else:  # aralıq yalnız static rejimdə qəbul olunur
        processing = {"type": "static"}
        if a.start is not None: processing["start_offset"] = "%ds" % a.start
        if a.end is not None: processing["end_offset"] = "%ds" % a.end
    start, data, model = time.time(), None, None
    for model in MODELS:
        left = BUDGET - (time.time() - start)
        if left < 30:
            print("KEÇİLDİ: vaxt bitdi, %s yoxlanmadı" % model, file=sys.stderr)
            break
        body = json.dumps({"model": model, "input": [{"type": "text", "text": question + RULES},
                                                     {"type": "video", "uri": uri, "processing": processing}]}).encode()
        try:
            with urlopen(Request(API, data=body, headers={"x-goog-api-key": key, "Content-Type": "application/json"}),
                         timeout=min(180, left)) as r:
                data = json.load(r)
            break
        except HTTPError as e:
            msg = e.read().decode("utf-8", "replace").replace(key, "[açar]")
            try:
                parsed = json.loads(msg)
                msg = (parsed[0] if isinstance(parsed, list) else parsed)["error"]["message"]
            except (ValueError, KeyError, TypeError, IndexError):
                pass
            if e.code not in (404, 429) and e.code < 500:
                sys.exit("ALINMADI: Google HTTP %d: %s" % (e.code, msg[:400]))
            print("KEÇİLDİ: %s: HTTP %d: %s" % (model, e.code, msg[:250]), file=sys.stderr)
        except (URLError, OSError) as e:
            print("KEÇİLDİ: %s: %s" % (model, e), file=sys.stderr)
    if data is None:
        print("EHTİYAT YOL: heç bir model cavab vermədi. Transkript yoluna keç.")
        sys.exit(75)
    text = "\n".join(c["text"] for s in data.get("steps", []) if s.get("type") == "model_output"
                     for c in s.get("content", []) if c.get("type") == "text" and c.get("text"))
    if not text:
        sys.exit("ALINMADI: cavabda mətn yoxdur (status: %s)" % data.get("status"))
    out = "STATUS: %s | model: %s | token: %s | vaxt: %.0f s\n\n%s" % (
        data.get("status"), model, (data.get("usage") or {}).get("total_tokens"), time.time() - start, text)
    print(out)
    if data.get("status") == "completed":
        os.makedirs(CACHE, mode=0o700, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(out)

if __name__ == "__main__":
    main()
