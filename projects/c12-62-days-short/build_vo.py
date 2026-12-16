"""Anika (hook) + Suraj -> vo/vo_full.wav (48k mono), trimmed + sped up; segs.json with times."""
import subprocess, json, numpy as np
SR = 48000
def load(f, tempo):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo={tempo}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(a, np.float32)
a, s = load('vo/anika.mp3', 1.06), load('vo/suraj.mp3', 1.12)
lead, gap = int(.12 * SR), int(.22 * SR)
out = np.concatenate([np.zeros(lead), a, np.zeros(gap), s, np.zeros(int(.8 * SR))]).astype(np.float32)
segs = [{'id': 'a', 's': lead / SR, 'e': (lead + len(a)) / SR}, {'id': 's', 's': (lead + len(a) + gap) / SR, 'e': (lead + len(a) + gap + len(s)) / SR}]
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', 'vo/vo_full.wav'], input=out.tobytes())
json.dump(segs, open('vo/segs.json', 'w')); print(segs, len(out) / SR)
