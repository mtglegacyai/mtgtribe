import cv2, numpy as np, subprocess, sys
def frame(path, t):
    p=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',path],capture_output=True,text=True).stdout.strip().split(',')
    w,h=int(p[0]),int(p[1])
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',path,'-frames:v','1','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,np.uint8).reshape(h,w); return a
for part,src,t in [('A','partA.mp4',1.0),('A','partA.mp4',8.0),('B','partB.mp4',3.0),('B','partB.mp4',10.0)]:
    o=frame(src,t).astype(np.float32); r=cv2.resize(frame('r'+part+'.mp4',t),(1280,720),interpolation=cv2.INTER_AREA).astype(np.float32)
    m=np.full(o.shape,255,np.uint8); m[:,380:1000]=0; m[560:,:]=0; m[:300,0:420]=0
    warp=np.eye(2,3,dtype=np.float32)
    cc,warp=cv2.findTransformECC(o,r,warp,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7),m,5)
    print(part,t,'cc',round(cc,4),'warp',np.round(warp,4).tolist())
