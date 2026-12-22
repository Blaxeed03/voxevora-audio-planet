import subprocess,soundfile as sf,numpy as np,sys
from kokoro_onnx import Kokoro
from PIL import Image,ImageDraw,ImageFont
from data import *
K=Kokoro('/home/user/yt/k.onnx','/home/user/yt/v.bin')
F='/usr/share/fonts/truetype/higgsfield/Montserrat-ExtraBold.ttf'
W,H=1920,1080
def font(s): return ImageFont.truetype(F,s)
def fit(d,t,s,w):
    while d.textlength(t,font=font(s))>w: s-=2
    return font(s)
yy,xx=np.mgrid[0:H,0:W]
g=np.clip(1-np.hypot((xx-W*.6)/1300,(yy-H*.5)/900),0,1)[...,None]
BG=Image.fromarray((np.array([6,9,15])+g*np.array([14,70,125])).astype('uint8'))
def paste(c,im,x,y,w,h):
    r=min(w/im.width,h/im.height); im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    px,py=x+(w-im.width)//2,y+(h-im.height)//2
    ImageDraw.Draw(c).rectangle([px-3,py-3,px+im.width+2,py+im.height+2],outline=(70,130,190),width=3); c.paste(im,(px,py))
def bullets(d,bl,x,y,w,step=None):
    for b in bl:
        lines=[];line=''
        for wd in b.split():
            if d.textlength(line+' '+wd,font=font(32))>w and line: lines.append(line);line=wd
            else: line=(line+' '+wd).strip()
        lines.append(line); d.rectangle([x,y+12,x+14,y+26],fill=(100,223,255))
        for l in lines: d.text((x+34,y),l,font=font(32),fill=(238,245,255)); y+=42
        y+=34
def banner(img,lines):
    c=Image.open(img).convert('RGB').resize((W,H),Image.LANCZOS); d=ImageDraw.Draw(c)
    return c,d
for p in P:
    if len(sys.argv)>1 and p['key'] not in sys.argv[1:]: continue
    k=p['key'];ui=Image.open(f'/home/user/yt/{k}.webp').convert('RGB');sc=[]
    c,d=banner('home.jpg',[]); d.rectangle([0,860,W,H],fill=(6,9,15))
    d.text((W/2,920),'VOXEVORA AUDIO PLANET  ·  De Biasio Music Production',font=font(44),fill='white',anchor='mm')
    d.text((W/2,1000),'DAW Converter and VST3 plugins  ·  Today: '+p['name'],font=font(36),fill=(100,223,255),anchor='mm')
    sc.append((c,INTRO+p['name'].replace('DBS','D B S')+'.'))
    c=BG.copy();d=ImageDraw.Draw(c)
    d.text((W/2,110),p['name'],font=fit(d,p['name'],90,1800),fill='white',anchor='mm'); d.text((W/2,200),p['tag'],font=font(42),fill=(100,223,255),anchor='mm')
    paste(c,ui,160,280,1600,740); sc.append((c,p['name'].replace('DBS','D B S')+'. '+p['tag'].replace('EQ','equalizer').replace('+','and')+'. Let us look at every part of it.'))
    for head,crop,bl,say in p['scenes']:
        c=BG.copy();d=ImageDraw.Draw(c)
        d.text((60,40),p['name'].upper(),font=font(28),fill=(141,220,248)); d.text((60,90),head,font=fit(d,head,70,1800),fill='white')
        if crop:
            x0,y0,x1,y1=crop;z=ui.crop((x0,y0,x1,y1))
            if (x1-x0)/(y1-y0)>2.2:
                paste(c,z,60,210,1800,400); m=ui.copy()
                ImageDraw.Draw(m).rectangle(crop,outline=(100,223,255),width=6); paste(c,m,60,640,820,400); bullets(d,bl,960,660,880)
            else:
                paste(c,z,60,220,1220,800); bullets(d,bl,1340,250,500)
        else:
            paste(c,ui,60,220,1220,800); bullets(d,bl,1340,250,500)
        sc.append((c,say))
    c,d=banner('contact.jpg',[]); d.rectangle([0,0,W,H-150],fill=(6,9,15))
    d.text((W/2,110),p['name'],font=font(70),fill='white',anchor='mm')
    d.text((W/2,200),f"{p['full']} €  ·  December: {p['dec']} €  ·  14-day free trial",font=font(36),fill=(100,223,255),anchor='mm')
    for j,(a,b) in enumerate([('Website',SITE),('Gumroad',GUM),('Shopify',SHOP),('Email',MAIL)]):
        y=330+j*130; d.text((W/2,y),a,font=font(30),fill=(141,220,248),anchor='mm'); d.text((W/2,y+52),b.replace('https://','').rstrip('/'),font=font(44),fill='white',anchor='mm')
    sc.append((Image.open('contact.jpg').convert('RGB').resize((W,H)),OUTRO.split('. You will')[0]+'.'))
    sc.append((c,'You will find every contact on screen and in the description. See you in the next video.'))
    parts=[]
    for i,(img,say) in enumerate(sc):
        n=f'{k}_{i}'; img.save(n+'.png')
        a,sr=K.create(say,voice='am_michael',speed=0.96,lang='en-us')
        a=np.concatenate([np.zeros(int(sr*.4)),a,np.zeros(int(sr*.6))]);sf.write(n+'.wav',a,sr);D=len(a)/sr
        subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',n+'.png','-i',n+'.wav','-vf',f'format=yuv420p,loop=-1:1,trim=duration={D:.3f},fade=in:d=0.3,fade=out:st={D-0.3:.3f}:d=0.3','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-ar','48000','-ac','2','-t',f'{D:.3f}',n+'.mp4'],check=True)
        parts.append(f"file '{n}.mp4'")
    open(k+'.txt','w').write('\n'.join(parts))
    subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i {k}.txt -c:v copy -af loudnorm=I=-15:TP=-1.5 -c:a aac -b:a 160k -ar 48000 -movflags +faststart tmp.mp4 && mv tmp.mp4 {k}.mp4',shell=True,check=True)
    print('OK',k,flush=True)
print('DONE')
