# -*- coding: utf-8 -*-
import math, random, subprocess, wave, struct
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS,T=1080,1920,24,15.0
D="/Users/mindproductions/Documents/INSTAGRAM NIEWYSLANE WIADOMOSCI"
FF=D+"/narzedzia/ffmpeg"; OUT=D+"/reels/dzien-03-reel.mp4"
DID="/System/Library/Fonts/Supplemental/Didot.ttc"
CREAM=(238,229,213); GOLD=(222,196,150); DIM=(120,114,104)
def F(i,s): return ImageFont.truetype(DID,s,index=i)
lines=[(0.3,"Dwie osoby.",0,100,540),(1.7,"Obie wiedzą, że druga czeka.",0,64,680),(3.3,"Żadna nie napisze pierwsza.",0,64,790)]
CT0,CT1,DAYS=5.2,8.4,438
late=[(9.0,"Duma jest tania. Do czasu.",0,64,1380)]
gold=[(10.8,"Wyślij to tej osobie.",1,70,1500),(11.6,"Ktoś musi być pierwszy.",1,70,1590)]
# audio
SR=44100;N=int(SR*T);buf=[0.0]*N
def add(t0,fr,dur,amp):
    s=int(t0*SR)
    for i in range(int(dur*SR)):
        if s+i>=N:break
        t=i/SR;e=math.exp(-t*2.0)*min(1,t*80)
        buf[s+i]+=(math.sin(2*math.pi*fr*t)+0.35*math.sin(4*math.pi*fr*t)+0.12*math.sin(6*math.pi*fr*t))*e*amp
ch=[[220,261.63,329.63,440],[174.61,220,261.63,349.23],[196,261.63,329.63,392],[196,246.94,293.66,392]]
t=0.3;k=0
while t<T-1:
    c=ch[(k//8)%4];add(t,c[[0,1,2,3,2,1,2,3][k%8]],2.5,0.16)
    if k%8==0:add(t,c[0]/2,3.5,0.2)
    t+=0.425;k+=1
random.seed(5)
def tick(t0,a):
    s=int(t0*SR)
    for i in range(int(0.02*SR)):
        if s+i<N:buf[s+i]+=math.sin(2*math.pi*1800*i/SR)*a*math.exp(-i/(SR*0.004))
tt=CT0
while tt<CT1: tick(tt,0.3); tt+=0.045
def thump(t0):
    add(t0,55,0.5,0.5)
for b in (CT1+0.2,CT1+0.9): thump(b)
m=max(abs(x) for x in buf);fo=int(2.5*SR)
w=wave.open("mus3.wav","w");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
for i,x in enumerate(buf):
    g=min(1,i/(SR*0.6))*min(1,(N-i)/fo);w.writeframes(struct.pack("<h",int(x/m*0.8*g*32767)))
w.close()
# obraz
random.seed(11)
base=Image.new("RGB",(W,H),(12,12,15))
v=Image.new("L",(W,H),0);ImageDraw.Draw(v).ellipse((-300,200,W+300,H-160),fill=255);v=v.filter(ImageFilter.GaussianBlur(260))
base=Image.composite(Image.new("RGB",(W,H),(30,28,32)),base,v)
hf=F(0,26);head="N I E W Y S Ł A N E   W I A D O M O Ś C I"
ImageDraw.Draw(base).text(((W-hf.getlength(head))/2,120),head,font=hf,fill=DIM)
grains=[Image.effect_noise((W//2,H//2),38).resize((W,H)).convert("L") for _ in range(6)]
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
bf=F(1,34);lf=F(1,44)
def txt(l,d,text,it,size,y,col,a):
    f=F(it,size)
    while f.getlength(text)>920 and size>40: size-=2;f=F(it,size)
    d.text(((W-f.getlength(text))/2,y),text,font=f,fill=col+(int(255*a),))
def frame(fi):
    t=fi/FPS;l=Image.new("RGBA",(W,H),(0,0,0,0));d=ImageDraw.Draw(l)
    for s,text,it,sz,y in lines+late: 
        a=ease((t-s)/0.8)
        if a>0:txt(l,d,text,it,sz,y,CREAM,a)
    for s,text,it,sz,y in gold:
        a=ease((t-s)/0.8)
        if a>0:txt(l,d,text,it,sz,y,GOLD,a)
    if t>=CT0-0.3:
        a=ease((t-(CT0-0.3))/0.5)
        n=int(DAYS*ease((t-CT0)/(CT1-CT0))) if t<CT1 else DAYS
        f=F(0,230);s=str(n)
        # drżenie liczby przy liczeniu
        jit=random.randint(-2,2) if CT0<t<CT1 else 0
        d.text(((W-f.getlength(s))/2+jit,980),s,font=f,fill=(GOLD if t>=CT1 else CREAM)+(int(255*a),))
        lab="dni ciszy";lf2=F(1,52)
        d.text(((W-lf2.getlength(lab))/2,1250),lab,font=lf2,fill=DIM+(int(255*a),))
    ba=ease((t-(T-2.0))/0.9)
    if ba>0:
        bt="wyślij komuś, kto zrozumie";d.text(((W-bf.getlength(bt))/2,H-160),bt,font=bf,fill=DIM+(int(255*ba),))
    img=base.copy().convert("RGBA");img.alpha_composite(l);img=img.convert("RGB")
    gr=grains[fi%6];img=Image.composite(Image.new("RGB",(W,H),(255,255,255)),img,gr.point(lambda p:12 if p>150 else 0))
    z=1.0+0.06*(t/T);cw,chh=int(W/z),int(H/z);x0=(W-cw)//2;y0=(H-chh)//2
    return img.crop((x0,y0,x0+cw,y0+chh)).resize((W,H),Image.LANCZOS)
p=subprocess.Popen([FF,"-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","mus3.wav",
 "-filter_complex","[1]aecho=0.8:0.6:350|700:0.35|0.2[a]","-map","0:v","-map","[a]","-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-preset","medium","-c:a","aac","-b:a","160k","-shortest",OUT],stdin=subprocess.PIPE)
for fi in range(int(T*FPS)):p.stdin.write(frame(fi).tobytes())
p.stdin.close();p.wait();print("ok")
