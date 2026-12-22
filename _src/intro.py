import cv2,subprocess,numpy as np
W,H=720,1280;F=30000/1001
def rd(f,t0,n):
    c=cv2.VideoCapture(f+'.mp4');c.set(cv2.CAP_PROP_POS_FRAMES,round(t0*F));o=[]
    for _ in range(n):
        ok,x=c.read();o.append(cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA))
    return o
n=lambda s:round(s*F)
s0=7.35;OFF=.13;A,B,C=n(.6),n(.88),n(1.0)
raw=rd('raw',s0+OFF,B+1);bg=rd('bg',s0+OFF,C+1);fin=rd('or',s0,n(2.05))
fr=[]
for i in range(n(2.05)):
    if i<A: fr.append(raw[i])
    elif i<B:
        k=(i-A+1)/(B-A);k=k*k*(3-2*k);x=int(W*(1-k));f=raw[i].copy();f[:,x:]=bg[i][:,x:]
        cv2.rectangle(f,(max(0,x-3),0),(x+3,H),(255,255,255),-1);fr.append(f)
    elif i<C: fr.append(bg[i])
    else: fr.append(fin[i])
for t,d in((.95,2.0),(5.35,1.4),(28.55,1.9)): fr+=rd('or',t,n(d))
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30000/1001 -i - -c:v libx264 -preset slow -crf 25 -pix_fmt yuv420p -movflags +faststart -an site/v/open.mp4',shell=True,stdin=subprocess.PIPE)
for f in fr:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
cv2.imwrite('site/img/open-poster.jpg',fr[0],[1,80]);cv2.imwrite('chk.jpg',cv2.resize(np.hstack([fr[i] for i in(0,A+4,B+1,C+2,n(1.35),n(3),n(4.6),n(6.8))]),(1600,356)))
