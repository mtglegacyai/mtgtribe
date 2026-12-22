# MTG in place of the man, nothing else changed: per frame, take only the changed person from the recast; captions, emojis,
# buttons, logo, inset photo and background stay the original's. Then the mtgtribe.com pill, top right. Original audio.
import cv2, numpy as np, subprocess, sys
WARP={'A':np.array([[1.0092,0,-6.18],[0.001,0.9824,8.84]],np.float32),'B':np.array([[1.0148,-0.0023,-7.4],[0.00035,0.9786,9.67]],np.float32)}
W_,H_=1280,720
def frames(path,w,h):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',path,'-vf','fps=30','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    while True:
        b=p.stdout.read(w*h*3)
        if len(b)<w*h*3: break
        yield np.frombuffer(b,np.uint8).reshape(h,w,3)
url=cv2.imread('url.png',cv2.IMREAD_UNCHANGED); ua=url[:,:,3:4].astype(np.float32)/255; uc=url[:,:,:3].astype(np.float32)
env=np.zeros((H_,W_),np.uint8); env[:, 300:1010]=255
k_close=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)); k_open=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)); k_dil=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W_}x{H_}','-r','30','-i','-','-i',sys.argv[1],
                      '-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
prev=None; n=0; dbg=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else []
for part,src in [('A','partA.mp4'),('B','partB.mp4')]:
    for o,r in zip(frames(src,1280,720),frames('r'+part+'.mp4',1344,768)):
        r=cv2.warpAffine(cv2.resize(r,(W_,H_),interpolation=cv2.INTER_AREA),WARP[part],(W_,H_),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        d=np.abs(o.astype(np.int16)-r.astype(np.int16)).max(2)
        m=((d>16)*255).astype(np.uint8)&env
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,k_open); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,k_close)
        # keep only the big connected parts (the person), not specks
        nl,lab,st,_=cv2.connectedComponentsWithStats(m)
        keep=np.zeros_like(m)
        for i in range(1,nl):
            if st[i,cv2.CC_STAT_AREA]>2500: keep[lab==i]=255
        m=cv2.dilate(keep,k_dil)
        # fill holes inside the person
        ff=m.copy(); cv2.floodFill(ff,None,(0,0),255); m=m|cv2.bitwise_not(ff)
        # protect the original's overlays: caption text, saturated stickers and logos, the window above the desk in part B
        hsv=cv2.cvtColor(o,cv2.COLOR_BGR2HSV)
        prot=np.zeros_like(m)
        band=o[560:700]
        txt=((band.min(2)>215)|((band[:,:,1]>190)&(band[:,:,2]<200)&(band[:,:,0]<120))).astype(np.uint8)*255
        rb=r[540:710]
        rtxt=((rb.min(2)>215)|((rb[:,:,1]>190)&(rb[:,:,2]<200)&(rb[:,:,0]<120))).astype(np.uint8)*255
        prot[540:710]=cv2.dilate(np.pad(txt,((20,10),(0,0))),np.ones((11,11),np.uint8))|cv2.dilate(rtxt,np.ones((11,11),np.uint8))
        sat=((hsv[:,:,1]>120)&(hsv[:,:,2]>120)).astype(np.uint8)*255; sat[330:]=0; sat[:,470:]=0
        prot|=cv2.dilate(sat,np.ones((15,15),np.uint8))
        if part=='B': prot[0:75,430:600]=255
        m=m&cv2.bitwise_not(prot)
        mf=cv2.GaussianBlur(m,(0,0),5).astype(np.float32)/255
        if prev is not None: mf=0.6*mf+0.4*prev
        prev=mf
        f=o.astype(np.float32)*(1-mf[...,None])+r.astype(np.float32)*mf[...,None]
        f=f*(1-ua)+uc*ua
        fr=np.clip(f,0,255).astype(np.uint8)
        if n in dbg: cv2.imwrite(f'dbg{n:04d}.jpg',fr); cv2.imwrite(f'dbgm{n:04d}.jpg',(mf*255).astype(np.uint8))
        out.stdin.write(fr.tobytes()); n+=1
out.stdin.close(); out.wait(); print('frames',n)
