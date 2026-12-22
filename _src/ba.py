# לפני ואחרי: קובץ אחד, בצד שמאל הגולמי ובצד ימין הערוך, אותו רגע בדיוק (כך הם לא יוצאים מסנכרון)
import cv2,subprocess,numpy as np,sys
raw,bgf=sys.argv[1:3];F=30000/1001;W,H=540,960;T0,END,OFF=3.5,11.7,.1
def op(f,t):
    c=cv2.VideoCapture(f);c.set(cv2.CAP_PROP_POS_FRAMES,round(t*F));return c
fi,ra,bg=op('v/w2.mp4',T0),op(raw,T0+OFF),op(bgf,T0+OFF);rs=lambda x,s=(W,H):cv2.resize(x,s,interpolation=cv2.INTER_AREA)
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {2*W}x{H} -r 30000/1001 -i - -c:v libx264 -preset veryfast -crf 25 -g 60 -pix_fmt yuv420p -movflags +faststart -an test/v/ba.mp4',shell=True,stdin=subprocess.PIPE)
S=(270,480);M=np.array([[.87,0,.065*270],[0,.87,.065*480]],np.float32);bad=0;keep=[]
g=lambda x:cv2.resize(cv2.cvtColor(x,6),S,interpolation=cv2.INTER_AREA)
N=round((END-T0)*F)
for i in range(N):
    e=rs(fi.read()[1]);r=rs(ra.read()[1]);b=rs(bg.read()[1])
    try:
        c,m=cv2.findTransformECC(g(e),g(b),M.copy(),cv2.MOTION_AFFINE,(3,30,1e-4),None,5)
        if c>.9 and .6<m[0,0]<1.1:M=m.astype(np.float32)
        else:bad+=1
    except cv2.error:bad+=1
    m=M.copy();m[:,2]*=W/270
    r=cv2.warpAffine(r,m,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    o=np.hstack([r,e]);p.stdin.write(o.tobytes())
    if i==20:cv2.imwrite('test/img/ba.jpg',o,[1,80])
    if i%22==5:keep.append(cv2.resize(np.vstack([r,e]),(140,498)))
p.stdin.close();p.wait();cv2.imwrite('/tmp/ba.jpg',np.hstack(keep));print(N,'bad',bad)
