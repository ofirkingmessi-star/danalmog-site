# הסרטון שבתוך ה-15: קטע מהסרטון של אור, בלי הכתוביות (הספרות חותכות אותן)
import cv2,numpy as np,subprocess
c=cv2.VideoCapture('v/w2.mp4');fps=c.get(5);c.set(1,int(13.6*fps));n=int(6.0*fps)
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 560x660 -r {fps} -i - -vf scale=600:-2 -c:v libx264 -crf 25 -preset veryfast -pix_fmt yuv420p -movflags +faststart test/v/n15.mp4',shell=True,stdin=subprocess.PIPE)
K=np.ones((9,9),np.uint8)
for i in range(n):
    ok,f=c.read()
    if not ok:break
    b=f[630:740]; lo=b.min(2)                       # אותיות לבנות: כל הערוצים בהירים
    m=cv2.dilate((lo>105).astype(np.uint8)*255,K)
    f[630:740]=cv2.inpaint(b,m,4,cv2.INPAINT_TELEA)
    p.stdin.write(f[225:885,72:632].tobytes())
p.stdin.close();p.wait()
