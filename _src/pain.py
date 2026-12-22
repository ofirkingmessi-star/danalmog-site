# קליפ לפתיחת הכאב: 1.4 שנ' גולמי, ואז העריכה נכנסת בבת אחת ונשארת
import cv2,subprocess,numpy as np
F=30000/1001;W,H=720,1280;T0=9.25;END=12.1;OFF=.1;n=lambda t:round((t-T0)*F);BG=n(10.65)
def op(f,t):
    c=cv2.VideoCapture(f+'.mp4');c.set(cv2.CAP_PROP_POS_FRAMES,round(t*F));return c
fi,ra,bg=op('or',T0),op('raw',T0+OFF),op('bg',T0+OFF);rs=lambda x:cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA)
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30000/1001 -i - -c:v libx264 -preset veryfast -crf 23 -pix_fmt yuv420p -movflags +faststart -an site/v/pain.mp4',shell=True,stdin=subprocess.PIPE)
M=np.array([[.87,0,.065*270],[0,.87,.065*480]],np.float32)
for i in range(n(END)):
    o=rs(fi.read()[1])
    if i<BG+8:
        r,b=rs(ra.read()[1]),rs(bg.read()[1]);g=lambda x:cv2.resize(cv2.cvtColor(x,6),(270,480))
        try:_,M=cv2.findTransformECC(g(o),g(b),M,cv2.MOTION_AFFINE,(3,40,1e-4),None,5)
        except cv2.error:pass
        m=M.copy();m[:,2]*=W/270;r=cv2.warpAffine(r,m,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        if i<BG:o=r
        else:
            k=(i-BG+1)/8;k=k*k*(3-2*k);x=int(W*(1-k));q=r.copy();q[:,x:]=o[:,x:]
            if k<1:q[:,max(0,x-3):x+3]=255
            o=q
    if i==0:cv2.imwrite('site/img/pain-poster.jpg',o,[1,80])
    p.stdin.write(o.tobytes())
for t,d in((20.6,2.4),(28.55,1.9)):
    c=op('or',t)
    for _ in range(round(d*F)):p.stdin.write(rs(c.read()[1]).tobytes())
p.stdin.close();p.wait()
# כרטיסי "סרטון שגללו הלאה": פריימים גולמיים, דהויים, עם מריחת תנועה
K=np.zeros((17,17),np.float32);K[:,8]=1/17
s=[]
for t in(3,14,20,27,34,41):
    f=rs(op('raw',t).read()[1]);f=cv2.resize(f,(360,640));y=cv2.cvtColor(f,6);f=cv2.addWeighted(f,.4,cv2.cvtColor(y,8),.5,0);s.append(cv2.filter2D(f,-1,K))
cv2.imwrite('site/img/feed.jpg',np.hstack(s),[1,72])
