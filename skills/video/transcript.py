# /// script
# requires-python = ">=3.10"
# dependencies = ["youtube-transcript-api==1.2.6"]
# ///
"""YouTube-un öz altyazısını oxuyur: açar, limit və video yükləmə yoxdur. Yalnız deyilənlər.

İstifadə: uv run --script transcript.py URL [--lang az,tr,en] [--start MM:SS] [--end MM:SS]
Kitabxana: github.com/jdepoix/youtube-transcript-api (MIT). Bloklansa, proksi və ya yan keçmə işlətmir.
"""
import argparse, sys
from video import YT, seconds
from youtube_transcript_api import YouTubeTranscriptApi

def clock(s):
    s = int(s); h, r = divmod(s, 3600)
    return "%d:%02d:%02d" % (h, r // 60, r % 60) if h else "%02d:%02d" % (r // 60, r % 60)

ap = argparse.ArgumentParser()
ap.add_argument("url"); ap.add_argument("--lang", default="")
ap.add_argument("--start", type=seconds, default=0); ap.add_argument("--end", type=seconds)
a = ap.parse_args()
m = YT.match(a.url)
if not m:
    sys.exit("ALINMADI: açıq YouTube linki lazımdır.")
try:
    tracks = list(YouTubeTranscriptApi().list(m.group(1)))
    want = [x.strip() for x in a.lang.split(",") if x.strip()]
    rank = lambda t: (want.index(t.language_code) if t.language_code in want else len(want), t.is_generated)
    track = min(tracks, key=rank)  # istənilən dil, sonra əl ilə yazılmış altyazı üstündür
    rows = track.fetch().to_raw_data()
except Exception as e:
    print("ALINMADI: %s. Brauzer transkripti yoluna keç." % type(e).__name__)
    sys.exit(75)
if not rows:
    print("ALINMADI: altyazı boşdur."); sys.exit(75)
print("STATUS: tamamlandı | dil: %s | %s | altyazının sonu: %s | mövcud dillər: %s\n" % (
    track.language_code, "avtomatik altyazı" if track.is_generated else "əl ilə yazılmış altyazı",
    clock(rows[-1]["start"] + rows[-1]["duration"]), ",".join(t.language_code for t in tracks)))
block, begin = [], None
for r in rows:
    if r["start"] < a.start or (a.end is not None and r["start"] >= a.end):
        continue
    if begin is None:
        begin = r["start"]
    block.append(" ".join(r["text"].split()))
    if r["start"] - begin >= 30:
        print("[%s] %s" % (clock(begin), " ".join(block))); block, begin = [], None
if block:
    print("[%s] %s" % (clock(begin), " ".join(block)))
