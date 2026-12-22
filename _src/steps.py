# פתיחה "נערך מול העיניים": גולמי, כתוביות, רקע, אנימציה, סאונד. הכול מהחומר של דן, ברצף אחד
import cv2,subprocess,numpy as np
F=30000/1001;W,H=720,1280;T0=9.25;END=16.6;OFF=.1
n=lambda t:round((t-T0)*F)
CAP,BG,AN,SN=n(9.92),n(10.85),n(12.13),n(13.4)
def op(f,t):
    c=cv2.VideoCapture(f+'.mp4');c.set(cv2.CAP_PROP_POS_FRAMES,round(t*F));return c
fi,ra,bg=op('or',T0),op('raw',T0+OFF),op('bg',T0+OFF)
rs=lambda x:cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA)
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30000/1001 -i - -ss {T0+OFF} -t {13.4-T0} -i raw.mp4 -ss 13.4 -t {END-13.4} -i or.mp4 -filter_complex "[1:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.05[a];[2:a]aresample=48000,aformat=channel_layouts=stereo[b];[a][b]concat=n=2:v=0:a=1[o]" -map 0:v -map "[o]" -c:v libx264 -preset slow -crf 25 -pix_fmt yuv420p -c:a aac -b:a 112k -movflags +faststart -shortest site/v/steps.mp4',shell=True,stdin=subprocess.PIPE)
M=np.array([[.87,0,.065*W],[0,.87,.065*H]],np.float32);small=(270,480);keep=[]
for i in range(n(END)):
    f=rs(fi.read()[1])
    if i<AN:
        r,b=rs(ra.read()[1]),rs(bg.read()[1])
        g=lambda x:cv2.resize(cv2.cvtColor(x,6),small)
        m=M.copy();m[:,2]*=270/W
        try:_,m=cv2.findTransformECC(g(f),g(b),m,cv2.MOTION_AFFINE,(3,40,1e-4),None,5);m[:,2]*=W/270;M=m.astype(np.float32)
        except cv2.error:pass
        w=lambda x:cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        r,b=w(r),w(b)
        a=cv2.absdiff(f,b).max(2).astype(np.float32);a[:int(H*.49)]=0;a[int(H*.585):]=0
        a=cv2.GaussianBlur(np.clip((a-45)/90,0,1),(3,3),0)[...,None]
        rc=(r*(1-a)+f*a).astype(np.uint8)
        if i<CAP:o=r
        elif i<BG:o=rc
        else:
            k=min(1,(i-BG+1)/8);k=k*k*(3-2*k);x=int(W*(1-k));o=rc.copy();o[:,x:]=f[:,x:]
            if k<1:o[:,max(0,x-3):x+3]=255
    else:o=f
    p.stdin.write(o.tobytes())
    if i in(2,CAP+6,BG+4,BG+20,AN+22,SN+20):keep.append(cv2.resize(o,(240,427)))
    if i==CAP+6:cv2.imwrite('site/img/steps-poster.jpg',o,[1,80])
p.stdin.close();p.wait();cv2.imwrite('st.jpg',np.hstack(keep))
print('steps at',[round(x/F,2) for x in(CAP,BG,AN,SN)])
