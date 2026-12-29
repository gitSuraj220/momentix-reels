"""python3 engine/review/add.py <id> "<title>" <review.mp4> [timeline.json ver] -> build/v/<id>.mp4 + build/videos.json (newest first)
review.mp4 = 720p copy under 25 MB (ffmpeg scale=720:-2 crf 25 maxrate 2600k). lines come from the project's timeline json."""
import sys,json,os,shutil,subprocess
D=os.path.dirname(os.path.abspath(__file__)); B=D+'/build'; os.makedirs(B+'/v',exist_ok=True)
i,t,src=sys.argv[1:4]; dst=f'{B}/v/{i}.mp4'; shutil.copy(src,dst)
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',dst]))
L=[]
if len(sys.argv)>5:
    for k,x in json.load(open(sys.argv[4]))[sys.argv[5]]['lines'].items(): L.append([x['s'],x['e'],x.get('t') or x.get('text') or ' '.join(w[0] if isinstance(w,list) else w.get('w','') for w in x.get('w',[]))])
P=D+'/videos.json'; V=[v for v in (json.load(open(P)) if os.path.exists(P) else []) if v['id']!=i]
V.insert(0,{'id':i,'title':t,'src':f'v/{i}.mp4','size':os.path.getsize(dst),'dur':round(dur,2),'lines':L}); json.dump(V,open(P,'w'),ensure_ascii=False,indent=0); print(i,dur,os.path.getsize(dst),L[:2])
