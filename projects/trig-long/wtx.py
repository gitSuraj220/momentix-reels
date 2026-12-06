import json, soundfile as sf, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('small', device='cpu', compute_type='int8')
for sp in ('F','M'):
    a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/{sp}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    segs,_ = m.transcribe(a, language='en', word_timestamps=True, beam_size=1, vad_filter=False)
    W = [{'w':w.word.strip(),'s':round(w.start,2),'e':round(w.end,2)} for s in segs for w in s.words]
    json.dump(W, open(f'vo/{sp}_wh.json','w')); print(sp, len(W), ' '.join(x['w'] for x in W[:40]))
