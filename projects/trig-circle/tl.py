import json
W = json.load(open('words.json')); M = json.load(open('vo/marks.json'))
import subprocess
d = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','vo/vo_full.wav'],capture_output=True,text=True).stdout)
json.dump({'T': {'end': round(d, 2)}, 'words': W, 'marks': M}, open('timeline.json', 'w')); print('end', d)
