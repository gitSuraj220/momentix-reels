"""Beat and onset finder (librosa) so cuts and SFX land on the music.

python3 engine/beats.py music.mp3 [--snap 2.31,4.8,...]   -> tempo, beat times, downbeats; snaps given cut times to the nearest beat
from engine.beats import beats, snap                           -> use inside render scripts

Use for Shorts cut to a music bed: put scene changes / big hits on downbeats (every 4th beat),
small pops on beats. Long VO-led videos keep using word alignment instead.
"""
import sys, json
import numpy as np, librosa

def beats(path, sr=22050):
    y, sr = librosa.load(path, sr=sr, mono=True)
    tempo, bf = librosa.beat.beat_track(y=y, sr=sr, units='frames', tightness=100)
    bt = librosa.frames_to_time(bf, sr=sr)
    oenv = librosa.onset.onset_strength(y=y, sr=sr)
    # downbeat guess: of the 4 phases, the one whose beats carry the most onset energy
    strength = oenv[np.minimum(bf, len(oenv) - 1)]
    phase = int(np.argmax([strength[p::4].mean() if len(strength[p::4]) else 0 for p in range(4)]))
    onsets = librosa.onset.onset_detect(onset_envelope=oenv, sr=sr, units='time', backtrack=True)
    return {'tempo': float(np.atleast_1d(tempo)[0]), 'beats': [round(float(t), 3) for t in bt],
            'downbeats': [round(float(t), 3) for t in bt[phase::4]], 'onsets': [round(float(t), 3) for t in onsets],
            'duration': round(len(y) / sr, 3)}

def snap(times, grid, max_shift=0.25):
    """Move each time to the nearest grid time if within max_shift seconds."""
    g = np.asarray(grid); out = []
    for t in times:
        k = int(np.argmin(np.abs(g - t))) if len(g) else -1
        out.append(round(float(g[k]), 3) if k >= 0 and abs(g[k] - t) <= max_shift else t)
    return out

if __name__ == '__main__':
    b = beats(sys.argv[1])
    print(f"tempo {b['tempo']:.1f} BPM · {len(b['beats'])} beats · {len(b['downbeats'])} downbeats · {b['duration']} s")
    print('first beats', b['beats'][:8]); print('downbeats', b['downbeats'][:8])
    if '--snap' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--snap') + 1].split(',')]
        print('snapped', snap(ts, b['beats']))
    if '--json' in sys.argv: json.dump(b, open(sys.argv[sys.argv.index('--json') + 1], 'w'))
