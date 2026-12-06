# facegrid.py video out.jpg [step] : mouth-and-cheeks close-ups every `step` s, labelled with the time and the word spoken
import sys, cv2, numpy as np, json
S='/tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad'
src,out=sys.argv[1],sys.argv[2]; step=float(sys.argv[3]) if len(sys.argv)>3 else 0.5; OFF=float(sys.argv[4]) if len(sys.argv)>4 else 0
W=json.load(open(S+'/mtg4/kit/words.json'))
cap=cv2.VideoCapture(src); fr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    fr.append(f)
YN=cv2.FaceDetectorYN_create(S+'/models/yunet.onnx','',(540,960),0.7)
tiles=[]; t=0.0
while t*25 < len(fr):
    f=fr[int(t*25)]; sm=cv2.resize(f,(540,960)); YN.setInputSize((540,960)); _,d=YN.detect(sm)
    tile=np.zeros((150,150,3),np.uint8)
    if d is not None:
        x,y,w,h=[2*v for v in max(d,key=lambda r:r[2]*r[3])[:4]]; c=int(x+w/2); m=int(y+h*0.55); r=int(h*0.6)
        cr=f[max(0,m-r):m+r,max(0,c-r):c+r]
        if cr.size: tile=cv2.resize(cr,(150,150))
    wd=[x[0] for x in W if x[1]-0.05<=t+OFF<=x[2]+0.05]
    cv2.putText(tile,f'{t+OFF:.1f}',(3,14),cv2.FONT_HERSHEY_SIMPLEX,.45,(0,255,255),1)
    if wd: cv2.putText(tile,wd[0][:9],(3,145),cv2.FONT_HERSHEY_SIMPLEX,.42,(255,255,255),1)
    tiles.append(tile); t=round(t+step,3)
cols=12
while len(tiles)%cols: tiles.append(np.zeros((150,150,3),np.uint8))
cv2.imwrite(out,np.vstack([np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]),[cv2.IMWRITE_JPEG_QUALITY,85])
print(len(tiles))
