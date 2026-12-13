"""Audio check for a finished episode mp4 (added 2026-12-12 after S3E4 played ~86 s with no voice).
Run: python3 -m bbanim.audiocheck out/<id>.mp4   (compose.py runs it automatically at the end).
FAILS (exit 1) if: there is no audio stream, the audio is shorter than the video by > 1 s, or any stretch of
near-silence (< -45 dB) lasts 4 s or more. Our mixes always have music or voice, so a 4 s hole means something dropped
out. Do NOT publish a video that fails this check."""
import re, subprocess, sys, json

def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", path],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout).get("streams", [])

def audiocheck(path, thresh_db=-45, min_gap=4.0):
    problems = []
    st = probe(path)
    a = [s for s in st if s.get("codec_type") == "audio"]; v = [s for s in st if s.get("codec_type") == "video"]
    if not a: return ["no audio stream"]
    da, dv = float(a[0].get("duration", 0) or 0), float(v[0].get("duration", 0) or 0) if v else 0
    if dv and da < dv - 1.0: problems.append(f"audio ({da:.1f}s) is shorter than video ({dv:.1f}s)")
    r = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", f"silencedetect=n={thresh_db}dB:d={min_gap}", "-f", "null", "-"],
                       capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", r.stderr)
    for i, s0 in enumerate(starts):
        if i < len(ends): problems.append(f"silent from {s0:.1f}s to {float(ends[i][0]):.1f}s ({float(ends[i][1]):.1f}s)")
        else: problems.append(f"silent from {s0:.1f}s to the end")
    return problems

if __name__ == "__main__":
    bad = audiocheck(sys.argv[1])
    for p in bad: print("AUDIO FAIL:", p)
    print("AUDIO OK" if not bad else "AUDIO CHECK FAILED: do not publish this video")
    sys.exit(1 if bad else 0)
