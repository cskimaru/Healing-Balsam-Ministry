import random, numpy as np
from PIL import Image, ImageFilter
OUT='assets/img/wash/'  # run from the repository root: python3 tools/make_watercolours.py
PAPER=(251,250,246)
def wash(w,h,colors,blobs,seed,name,edge_fade=True,q=72):
    rnd=random.Random(seed); np.random.seed(seed)
    img=Image.new('RGB',(w,h),PAPER); arr=np.asarray(img).astype(float)
    yy,xx=np.mgrid[0:h,0:w]
    for i in range(blobs):
        c=np.array(rnd.choice(colors),float)
        cx,cy=rnd.uniform(-.1,1.1)*w,rnd.uniform(-.1,1.1)*h
        rx,ry=rnd.uniform(.12,.38)*w,rnd.uniform(.12,.45)*h
        d=((xx-cx)/rx)**2+((yy-cy)/ry)**2
        # irregular edge
        def oct(div,blur):
            g=np.random.rand(max(2,h//div),max(2,w//div))
            im=Image.fromarray((g*255).astype('uint8')).resize((w,h),Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur))
            return np.asarray(im)/255.0
        n=oct(90,30)*.65+oct(30,10)*.25+oct(10,3)*.10
        a=np.clip(1-d+(n-.5)*1.1,0,1)**1.3*rnd.uniform(.35,.6)
        # pigment pooling at edges
        rim=np.exp(-((d-1)**2)/0.02)*.12
        a=np.clip(a+rim*(a>0),0,.85)[...,None]
        arr=arr*(1-a)+c*a
    out=Image.fromarray(arr.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
    grain=(np.random.rand(h,w,1)*6-3)
    out=Image.fromarray((np.asarray(out)+grain).clip(0,255).astype('uint8'))
    out.save(OUT+name,quality=q,method=6)
SAGE=(166,190,160);MOSS=(110,145,112);HONEY=(226,196,124);OCHRE=(212,170,92);BLUSH=(232,196,184);MIST=(196,214,204);SAND=(228,214,186)
wash(1600,900,[SAGE,MIST,HONEY,SAGE,MOSS],9,3,'hero.webp')
wash(1600,700,[HONEY,SAND,SAGE],7,11,'band-honey.webp')
wash(1600,700,[SAGE,MIST,MOSS],7,17,'band-sage.webp')
for i,(nm,cols) in enumerate([('sage',[SAGE,MIST]),('honey',[HONEY,SAND]),('blush',[BLUSH,SAND]),('mist',[MIST,SAGE]),('ochre',[OCHRE,HONEY]),('moss',[MOSS,SAGE]),('sand',[SAND,BLUSH])]):
    wash(600,450,cols,6,40+i,f'tile-{nm}.webp',q=70)
