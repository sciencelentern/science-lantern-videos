import json,sys,subprocess,os
sys.path.insert(0,os.path.dirname(__file__)); from sent import parse
R='/home/user/science-lantern-videos'; M=R+'/manim/fun/media/videos/'
tr=json.load(open(os.path.dirname(__file__)+'/tr.json'))
def ts(t): h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: AR,Cairo,58,&H00FFFFFF,&H00FFFFFF,&H50000000,&H50000000,1,0,0,0,100,100,0,0,3,18,0,2,110,110,330,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for name in (sys.argv[1:] or tr):
    v=tr[name]; f=parse(M+v['srt'])
    # sentence groups from sent.sentences
    from sent import sentences
    ss=sentences(M+v['srt']); ev=[]
    segs=v['seg']
    for k,((a,b),txt) in enumerate(segs):
        st=ss[a][0]; en=ss[b][1]+0.25
        if k+1<len(segs): en=min(en, ss[segs[k+1][0][0]][0]-0.02)   # never overlap the next line
        ev.append(f"Dialogue: 0,{ts(st)},{ts(en)},AR,,0,0,0,,{txt}")
    ass=os.path.dirname(__file__)+f'/{name}.ass'; open(ass,'w').write(hdr+'\n'.join(ev)+'\n')
    dd=v.get("dir","videos/fun/shorts"); src=f"{R}/{dd}/{name}_EN_9x16.mp4"; out=f"{R}/{dd}/{name}_EN-ARsub_9x16.mp4"
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf',f"ass={ass}",'-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out],check=True)
    print('OK',out.split('/')[-1])
