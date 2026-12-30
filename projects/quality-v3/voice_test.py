from PIL import Image,ImageDraw,ImageFont
import subprocess,glob,sys
P=sys.argv[1]; f=lambda z:ImageFont.truetype(P,z)
C=[('0','1','OLD VOICE STYLE','Top 30 video, as it is now'),('A','2','YOUR VOICE, NEW ACTING','same voice, now with emotion and pauses'),('B','3','KRISHNA','studio-recorded Hindi actor voice'),('C','4','ABHII','young, natural Hindi voice')]
fl=[]
for k,n,a,b in C:
    im=Image.new('RGB',(1280,720),'#14110e'); d=ImageDraw.Draw(im); d.text((640,250),n,font=f(230),fill='#ffd43a',anchor='mm'); d.text((640,450),a,font=f(64),fill='white',anchor='mm'); d.text((640,530),b,font=f(34),fill='#b9b0a4',anchor='mm'); im.save(f'c{k}.png')
    D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'voice_{k}.wav']))+1.4
    subprocess.run(['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-i',f'c{k}.png','-i',f'voice_{k}.wav','-af','adelay=700:all=1,apad','-t',f'{D:.2f}','-c:v','libx264','-pix_fmt','yuv420p','-crf','25','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',f's{k}.mp4'],check=True); fl.append(f"file 's{k}.mp4'"); print(k,D)
open('l.txt','w').write('\n'.join(fl)); subprocess.run('ffmpeg -y -v error -f concat -safe 0 -i l.txt -c copy voice_test.mp4',shell=True,check=True)
