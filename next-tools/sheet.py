import sys,glob,os
from PIL import Image,ImageDraw
d,o,cols,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);F=sorted(glob.glob(d+'/*.jpg'))
per=int(sys.argv[5]) if len(sys.argv)>5 else 40
for p in range(0,len(F),per):
    T=[]
    for f in F[p:p+per]:
        i=Image.open(f).convert('RGB');i=i.resize((w,int(i.height*w/i.width)));ImageDraw.Draw(i).text((4,4),os.path.basename(f)[:-4][:34],fill=(200,0,0));T.append(i)
    h=max(t.height for t in T);r=-(-len(T)//cols);S=Image.new('RGB',(cols*w,r*h),'white')
    for k,t in enumerate(T):S.paste(t,((k%cols)*w,(k//cols)*h))
    S.save(f'{o}_{p//per}.jpg',quality=82);print(f'{o}_{p//per}.jpg',S.size)
