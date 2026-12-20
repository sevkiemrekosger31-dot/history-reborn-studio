"""Shot plan for the reviewed Wright photographs. Times refer to the selected take only."""
from pathlib import Path
import os, subprocess, json, hashlib, math
import make_history_video as movie
from make_history_video import OUT, run, duration, stamp, score
from flight import TEXT, TITLE

TAKE = {
'voice.mp3':'2fc4ba9b7cba5c5157b136ee081bb6771f8b8c970cd549db5838bb8b43c82552',
'after.jpg':'23315ef465ec6d3a5cd8c90fc82428c599fbff0adb3e19d4830f55097f9aa571',
'first.jpg':'5021d6cd61d28e64caf4f235194bf2ea115022d7cb0e24c036e957610d8ae763',
'fourth.jpg':'846c48b3c0477334d360b875c798ea3bad18059b3492e83e419dab8c9a4bea22',
'third.jpg':'87b9ec5584268a4b33c997f843427823d1a68522f4d5a9260eb1a8301469566b',
'flight.json':'97278827372e262fd2db8c756f366d4d74d695bc3c4304254af24ecb1009938f',
'youtube_metadata.json':'4a2fb061e8b2be1545cafd202993b777ec180762ab1dcd0c986027429a756288'}
# start, image, center in the original negative, width of crop, camera move, label, annotation
PLAN = [
(0,'first',622,319,724,1.11,'12 SECONDS','THE FIRST FLIGHT'),
(2.96,'first',831,341,287,1.23,'WILBUR','RUNNING BESIDE THE FLYER'),
(6.24,'first',565,324,238,1.15,'ORVILLE','ON THE LOWER WING'),
(9.96,'first',518,364,962,.93,'DEC 17, 1903','NEAR KITTY HAWK  /  NC'),
(14.93,'fourth',694,342,534,1.17,'SOFT SAND','THE LAUNCH SITE'),
(17.68,'first',367,402,560,1.25,'THE RAIL','DETAIL  /  FIRST FLIGHT'),
(20.44,'first',552,348,415,.81,'10:35 AM','DECEMBER 17, 1903'),
(23.76,'first',608,315,726,.85,'LIFTOFF','PHOTOGRAPH  /  JOHN T. DANIELS'),
(27.64,'first',571,310,451,1.16,'FLIGHT 01','ORVILLE WRIGHT'),
(29.55,'first',589,315,700,1.08,'120 FEET','12 SECONDS  /  FLIGHT 01'),
(32.32,'third',366,376,687,1.14,'FLIGHT 03','ORVILLE WRIGHT'),
(34.0,'fourth',396,299,676,1.33,'FLIGHT 04','AFTER LANDING  /  WILBUR WRIGHT'),
(35.77,'chart',0,0,0,1,'852 FEET','59 SECONDS  /  FLIGHT 04'),
(39.25,'after',342,190,540,1.15,'AFTER THE GUST','THE DAMAGED FLYER'),
(42.97,'first',621,323,594,.78,'12 SECONDS','BACK TO THE FIRST FLIGHT'),
(45.0,'first',531,364,898,.93,'THE WRIGHT FLYER','DECEMBER 17, 1903')]
# Timings manually matched to the original Fish recording.
LINES = [(0,'This first flight'),(1.17,'lasted just'),(1.8,'twelve seconds.'),(3.02,'Look at the man'),(3.76,'running beside it.'),(4.84,"That's Wilbur Wright."),
(6.28,'His brother Orville'),(7.1,'is lying on'),(7.73,'the lower wing,'),(8.53,'flying the machine.'),
(10.11,"It's December"),(10.84,'seventeenth,'),(11.65,'nineteen oh three,'),(12.9,'near Kitty Hawk,'),(13.75,'North Carolina.'),
(14.97,'The sand is too soft'),(16.27,'for ordinary wheels.'),(17.71,'So the brothers'),(18.39,'launch their airplane'),(19.43,'from a rail.'),
(20.51,'At ten thirty-five,'),(21.94,'Orville releases'),(22.92,'the wire.'),(23.8,'As the Flyer'),(24.56,'lifts off,'),(25.36,'John Daniels trips'),(26.28,'the camera shutter.'),
(27.7,'The Flyer pitches'),(28.59,'up and down,'),(29.63,'then lands a hundred'),(30.59,'and twenty feet'),(31.39,'from the rail.'),
(32.4,'The brothers'),(33.01,'take turns.'),(34.04,'On the fourth flight,'),(35.12,'Wilbur covers'),(35.85,'eight hundred and'),(36.49,'fifty-two feet'),(37.4,'in fifty-nine'),(38.35,'seconds.'),
(39.32,'Then, on the ground,'),(40.83,'a gust flips'),(41.65,'the Flyer over.'),(43.06,'Look back at that'),(43.77,'first photograph.'),
(45.03,'The airplane you see'),(46.04,'in the air'),(46.64,'will never fly again.')]
assert ' '.join(t for _,t in LINES)==TEXT.replace('\n\n',' ')

def make_labels(length):
    lines=['''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Label,DejaVu Sans,55,&H00F6FAFF,&H00FFFFFF,&H00151515,&H90000000,-1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
Style: Speech,DejaVu Sans,66,&H00FFFFFF,&H00FFFFFF,&H000A0D0E,&H90000000,-1,0,0,0,100,100,0,0,1,4,1,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text''']
    def add(t,u,x,y,size,value,style='Label',color='EFF6FA',extra=''):
        s=r'{\pos(%d,%d)\fs%d\1c&H%s&%s}'%(x,y,size,color,extra)
        lines.append(f'Dialogue: 0,{stamp(t)},{stamp(u)},{style},,0,0,0,,{s}{value}')
    for k,(t,photo,_,_,_,_,title,detail) in enumerate(PLAN):
        u=PLAN[k+1][0] if k+1<len(PLAN) else length
        add(t,u,540,183,33,'HISTORY REBORN',color='78CAFD',extra=r'\fsp7')
        add(t,u,540,323,104 if len(title)<12 else 80,title,extra='' if k == 0 else r'\fad(80,55)')
        add(t,u,540,428,35,detail,color='78CAFD',extra=r'\fsp2')
        add(t,u,540,1592,27,('NATIONAL PARK SERVICE' if photo=='after' else ('DISTANCE FLOWN  /  NPS' if photo=='chart' else 'LIBRARY OF CONGRESS')),color='B4BFC1',extra=r'\fsp4')
    for k,(t,line) in enumerate(LINES):
        stop=LINES[k+1][0] if k+1<len(LINES) else length
        add(t,stop,516,1426,68,line,'Speech','78DAFF' if k in (2,5,7,12,19,20,30,37,39,47) else 'FFFFFF')
    for i,(number,label) in enumerate([(120,'01'),(175,'02'),(200,'03'),(852,'04')]):
        y=671+i*164
        add(35.77,39.25,112,y,39,label,color='78CAFD')
        add(35.77,39.25,873,y,44,str(number)+' FT')
    (OUT/'subtitles.ass').write_text('\n'.join(lines)+'\n')

def render():
    for file, digest in TAKE.items():
        assert hashlib.sha256((OUT/file).read_bytes()).hexdigest()==digest, file
    data=movie.load_approved()
    assert data['title']==TITLE and data['narration']==TEXT
    length=duration(OUT/'voice.mp3')
    assert 48.2<length<48.5
    make_labels(length)
    clips=[]; events=[]
    for k,(start,pic,cx,cy,w,zm,_,_) in enumerate(PLAN):
        a=round(start*25)
        b=round(PLAN[k+1][0]*25) if k+1<len(PLAN) else round(length*25)
        frames=b-a
        events.append((1+int(start>=9.96)+int(start>=20.44)+int(start>=32.32),0 if k in [0,3,6,10] else k%4,a,b))
        name=f'arch{k:02}.mp4'
        if pic=='chart':
            inp=['-f','lavfi','-i','color=c=0x12191e:s=1080x1920:r=25']
            vf=','.join(f'drawbox=x=182:y={641+i*164}:w={round(567*distance/852)}:h=60:c={"0xfcca78" if i==3 else "0xc9d5d9"}:t=fill' for i,distance in enumerate((120,175,200,852)))
        else:
            inp=['-i',str(OUT/(pic+'.jpg'))]
            srcw=638 if pic=='after' else 1024
            z0=max(1,srcw/w);z1=max(1,z0*zm)
            z=f'{z0}+({z1-z0})*(0.5-0.5*cos(PI*on/{frames-1}))'
            vf=(f"scale=4096:-2:flags=lanczos,zoompan=z='{z}':x='{cx/srcw}*iw-iw/zoom/2':y='{cy/srcw}*iw-ih/zoom/2':"
                f"d={frames}:s=1440x1038:fps=25,crop=1440:976,scale=1080:732,setsar=1,format=yuv444p,"
                "eq=contrast=1.14:brightness=0.011:saturation=0,colorbalance=rs=.033:gs=.009:bs=-.014:rh=.044:gh=.013:bh=-.04,"
                "pad=1080:1920:0:535:color=0x12191e,drawbox=x=0:y=532:w=1080:h=3:c=0xd4ad69:t=fill,drawbox=x=0:y=1267:w=1080:h=3:c=0xd4ad69:t=fill")
        vf+=f",drawbox=x=413:y=510:w=254:h=4:c=0x455053:t=fill,drawbox=x=413:y=510:w={round(254*(k+1)/len(PLAN))}:h=4:c=0xfcca78:t=fill,format=yuv420p"
        run(['ffmpeg','-v','error','-y','-filter_threads','3',*inp,'-vf',vf,'-frames:v',str(frames),'-c:v','libx264','-crf','17','-threads','3','-preset','veryfast',str(OUT/name)])
        clips.append("file '"+name+"'")
    (OUT/'archive.txt').write_text('\n'.join(clips)+'\n')
    score(TEXT,events,length)
    final=OUT/'history_short.mp4'
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(OUT/'archive.txt'),'-i',str(OUT/'voice.mp3'),'-i',str(OUT/'score.wav'),
         '-filter_complex','[1:a]loudnorm=I=-16:TP=-2:LRA=9,aresample=48000[v];[2:a]aresample=48000[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.93:level=0[a]',
         '-vf','ass=output/subtitles.ass','-map','0:v','-map','[a]','-c:v','libx264','-threads','3','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','160k','-t',str(length),'-movflags','+faststart',str(final)])
    video,audio=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(final)]))['streams']
    assert (video['width'],video['height'],video['codec_name'],audio['codec_name'])==(1080,1920,'h264','aac')
    assert abs(float(video['duration'])-float(audio['duration']))<.1 and 45<=duration(final)<=90
    print('Validated historical edit',duration(final),hashlib.sha256(final.read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    render()
