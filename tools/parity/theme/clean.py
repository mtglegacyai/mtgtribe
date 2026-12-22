import cv2,numpy as np,os
c=cv2.VideoCapture('/root/.claude/uploads/b28f7d8c-325f-5f8c-9d91-15ae37f7901e/26d7c908-Parity_Theme.mp4')
F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(f[8:808, 9:871])
F=np.stack(F); P=319
# median over the repeats of the loop: the passing cursor ring and compression noise drop out
loop=np.stack([np.median(F[i::P],axis=0).astype(np.uint8) for i in range(P)])
del F
mn=cv2.cvtColor(np.min(loop,axis=0),cv2.COLOR_BGR2GRAY)
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45))
th=cv2.morphologyEx(mn,cv2.MORPH_TOPHAT,k)
mask=(th>12).astype(np.uint8)*255
# only where the words are (and the pointer), so bright spots of the pictures are never touched
keep=np.zeros_like(mask)
keep[200:678, 70:690]=255; keep[215:250, 670:720]=255
mask&=keep
mask=cv2.dilate(mask,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
h,w=mask.shape
corner=np.full((h,w),255,np.uint8); r=34
cv2.rectangle(corner,(r,0),(w-r-1,h-1),0,-1); cv2.rectangle(corner,(0,r),(w-1,h-r-1),0,-1)
for cx,cy in [(r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1)]: cv2.circle(corner,(cx,cy),r-3,0,-1)
mask|=corner
cv2.imwrite('mask.png',mask)
os.makedirs('clean',exist_ok=True)
for i in range(P):
    o=cv2.inpaint(loop[i],mask,9,cv2.INPAINT_NS); a=cv2.GaussianBlur(mask,(31,31),0).astype(np.float32)[...,None]/255; cv2.imwrite(f"clean/{i:04d}.png",(o*(1-a)+cv2.GaussianBlur(o,(21,21),0)*a).astype(np.uint8))
print('done',loop.shape)
