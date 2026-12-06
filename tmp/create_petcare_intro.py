from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os, subprocess
import numpy as np
W,H,FPS=1280,720,24
OUT='output/presentation/PetCare-Introduction-Demo-Sans-Son.mp4'
TMP='tmp/petcare_intro_frames'
os.makedirs(TMP,exist_ok=True)
fonts={
 'reg':'C:/Windows/Fonts/segoeui.ttf',
 'bold':'C:/Windows/Fonts/segoeuib.ttf',
 'light':'C:/Windows/Fonts/segoeuil.ttf'
}
def font(sz,bold=False,light=False):
 key='bold' if bold else ('light' if light else 'reg')
 try:return ImageFont.truetype(fonts[key],sz)
 except:return ImageFont.load_default()
def ease(x): x=max(0,min(1,x));return x*x*(3-2*x)
def color(hex):
 hex=hex.lstrip('#');return tuple(int(hex[i:i+2],16) for i in (0,2,4))
BG1=color('#082B36'); BG2=color('#0C3944'); TEAL=color('#16B8A9'); MINT=color('#92DFD2'); WHITE=color('#F5FAF9'); MUTED=color('#B2C9CA'); ORANGE=color('#FF845F'); GOLD=color('#F7BD4F'); BLUE=color('#54A9E8'); GREEN=color('#42BE8A')
def base(t):
 y,x=np.mgrid[0:H,0:W]; k=np.clip((x/W*.55+y/H*.45),0,1)[...,None]
 a=np.array(BG1,dtype=np.float32);b=np.array(BG2,dtype=np.float32)
 arr=(a*(1-k)+b*k).astype('uint8'); im=Image.fromarray(arr,'RGB'); d=ImageDraw.Draw(im,'RGBA')
 # moving soft halos and technical grid
 cx=int(960+70*math.sin(t*.28));cy=int(100+36*math.cos(t*.3))
 for rad,alpha in [(250,9),(170,10),(85,12)]:d.ellipse((cx-rad,cy-rad,cx+rad,cy+rad),fill=(22,184,169,alpha))
 for x0 in range(44,W,64):d.line((x0,0,x0,H),fill=(180,230,225,8),width=1)
 for y0 in range(20,H,64):d.line((0,y0,W,y0),fill=(180,230,225,7),width=1)
 for i in range(26):
  xx=(i*179+int(t*18))%W; yy=(i*97+int(t*8))%H
  d.ellipse((xx,yy,xx+2,yy+2),fill=(182,228,220,65))
 return im
def txt(d,xy,s,size=24,fill=WHITE,bold=False,anchor=None):d.text(xy,s,font=font(size,bold),fill=fill,anchor=anchor)
def rr(d,box,fill,outline=None,r=18,w=2):d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=w if outline else 1)
def line(d,pts,fill=TEAL,w=3):d.line(pts,fill=fill,width=w,joint='curve')
def label(d,x,y,s,c=TEAL):
 d.rounded_rectangle((x,y,x+10,y+10),radius=5,fill=c); txt(d,(x+20,y-7),s,16,MUTED,True)
def icon(d,cx,cy,kind,c):
 # simple consistent line icons inside circle
 d.ellipse((cx-32,cy-32,cx+32,cy+32),fill=(*c,255))
 ink=BG1
 if kind=='owner':
  d.ellipse((cx-13,cy-15,cx-1,cy-3),fill=ink);d.ellipse((cx+5,cy-13,cx+15,cy-3),fill=ink)
  d.arc((cx-22,cy-4,cx+5,cy+20),180,355,fill=ink,width=5);d.arc((cx+1,cy-3,cx+23,cy+18),185,350,fill=ink,width=5)
 elif kind=='animal':
  # pawprint
  d.ellipse((cx-14,cy-2,cx+14,cy+20),fill=ink)
  for ox,oy in [(-14,-13),(-5,-21),(7,-20),(16,-11)]:d.ellipse((cx+ox-5,cy+oy-5,cx+ox+5,cy+oy+5),fill=ink)
 elif kind=='calendar':
  d.rounded_rectangle((cx-17,cy-14,cx+17,cy+17),radius=4,outline=ink,width=3);line(d,[(cx-16,cy-5),(cx+16,cy-5)],ink,3)
  line(d,[(cx-8,cy-20),(cx-8,cy-10)],ink,3);line(d,[(cx+8,cy-20),(cx+8,cy-10)],ink,3);line(d,[(cx-8,cy+6),(cx-2,cy+11),(cx+9,cy+0)],ink,3)
 elif kind=='vaccine':
  line(d,[(cx-15,cy+13),(cx+13,cy-15)],ink,7);line(d,[(cx-20,cy+8),(cx-10,cy+18)],ink,3);line(d,[(cx+7,cy-20),(cx+19,cy-8)],ink,3);line(d,[(cx-2,cy-1),(cx+5,cy+6)],ink,3)
 elif kind=='web':
  rr(d,(cx-18,cy-13,cx+18,cy+14),None,ink,4,3);line(d,[(cx-7,cy+21),(cx+7,cy+21)],ink,3);line(d,[(cx,cy+14),(cx,cy+21)],ink,3)

def scene(t,idx):
 im=base(t);d=ImageDraw.Draw(im,'RGBA');p=(t-idx*4)/4; q=ease(p)
 if idx==0:
  # title with orbit illustration
  txt(d,(72,64),'LSI3  ·  ARCHITECTURE SOA',17,TEAL,True)
  txt(d,(68,150),'PetCare',76,WHITE,True)
  txt(d,(74,246),'Gestion d’une clinique vétérinaire',34,MINT,False)
  txt(d,(76,318),'Centraliser les dossiers et simplifier le suivi',23,MUTED)
  # orbital cards
  cx,cy=965,350; d.ellipse((cx-175,cy-175,cx+175,cy+175),outline=(22,184,169,90),width=2)
  d.ellipse((cx-80,cy-80,cx+80,cy+80),fill=(*TEAL,255)); icon(d,cx,cy,'animal',MINT)
  nodes=[(-145,0,'vaccine',BLUE),(145,0,'owner',ORANGE),(0,-145,'owner',TEAL),(0,145,'calendar',GOLD)]
  for ox,oy,k,c in nodes:
   line(d,[(cx+ox*.52,cy+oy*.52),(cx+ox*.77,cy+oy*.77)],(117,186,184,115),3);icon(d,cx+ox,cy+oy,k,c)
 elif idx==1:
  txt(d,(70,54),'LE BESOIN',16,TEAL,True);txt(d,(70,92),'Des dossiers liés, un suivi plus clair',38,WHITE,True)
  txt(d,(72,151),'Propriétaires · animaux · rendez-vous · vaccinations',22,MUTED)
  # left messy cards
  rr(d,(75,245,455,535),(13,52,63,220),(100,150,155,70),20)
  txt(d,(105,265),'Informations dispersées',20,WHITE,True)
  cards=[('Propriétaire','Coordonnées',ORANGE),('Animal','Espèce · âge',BLUE),('Rendez-vous','Date · statut',GOLD),('Vaccination','Vaccin · date',TEAL)]
  for i,(a,b,c) in enumerate(cards):
   x=105+(i%2)*160;y=316+(i//2)*93
   rr(d,(x,y,x+145,y+70),(255,255,255,18),(*c,120),13)
   txt(d,(x+13,y+12),a,15,WHITE,True);txt(d,(x+13,y+39),b,13,MUTED)
  # merge arrow
  line(d,[(490,390),(620,390)],TEAL,5);d.polygon([(620,380),(641,390),(620,400)],fill=TEAL)
  rr(d,(675,225,1195,555),(242,249,248,255),(22,184,169,200),23)
  txt(d,(710,252),'PetCare',23,BG1,True);txt(d,(710,292),'Un espace unique pour retrouver l’essentiel',17,(84,119,124))
  for i,(a,b,c) in enumerate(cards):
   x=710+(i%2)*220;y=350+(i//2)*88
   rr(d,(x,y,x+195,y+68),(255,255,255,255),(210,226,224,255),12)
   icon(d,x+35,y+34,['owner','animal','calendar','vaccine'][i],c)
   txt(d,(x+72,y+13),a,15,BG1,True);txt(d,(x+72,y+38),b,12,(84,119,124))
 elif idx==2:
  txt(d,(70,54),'CE QUE FAIT PETCARE',16,TEAL,True);txt(d,(70,92),'Les fonctions principales',42,WHITE,True)
  txt(d,(72,157),'Du dossier de l’animal au rappel vaccinal',22,MUTED)
  items=[('owner','Propriétaires','Créer et consulter les coordonnées',TEAL),('animal','Animaux','Enregistrer espèce, âge et propriétaire',ORANGE),('calendar','Rendez-vous','Demander une visite, suivre son statut',GOLD),('vaccine','Vaccinations','Consulter les vaccins et leurs dates',BLUE)]
  for i,(kind,title,desc,c) in enumerate(items):
   x=78+(i%2)*575;y=244+(i//2)*178;offset=max(0,1-q*1.5)*26
   rr(d,(x+offset,y,x+535+offset,y+136),(14,57,68,235),(103,152,154,80),22)
   icon(d,x+62+offset,y+68,kind,c);txt(d,(x+120+offset,y+31),title,24,WHITE,True);txt(d,(x+120+offset,y+75),desc,18,MUTED)
  rr(d,(424,626,856,673),(22,184,169,35),(22,184,169,120),18)
  txt(d,(640,649),'+ Catalogue XML · calcul du rappel SOAP',16,MINT,True,anchor='mm')
 elif idx==3:
  txt(d,(70,54),'ARCHITECTURE EN BREF',16,TEAL,True);txt(d,(70,92),'Trois parcours, chacun son rôle',42,WHITE,True)
  txt(d,(72,157),'Le navigateur échange avec les services hébergés sur Tomcat',21,MUTED)
  # client column
  rr(d,(70,256,300,538),(14,57,68,235),(117,180,175,100),20);icon(d,185,322,'web',TEAL);txt(d,(185,384),'INTERFACE WEB',17,WHITE,True,anchor='mm');txt(d,(185,423),'HTML · CSS · JavaScript',15,MUTED,anchor='mm')
  # server container
  rr(d,(410,228,896,566),(19,71,81,220),(22,184,169,160),22);txt(d,(653,250),'TOMCAT · APPLICATION JAVA',15,MINT,True,anchor='mm')
  rows=[('REST · JSON','Dossiers et CRUD',TEAL),('SOAP · XML','Calcul du rappel',ORANGE),('Catalogue XML','XSD · XPath',GOLD)]
  for i,(a,b,c) in enumerate(rows):
   y=292+i*82;rr(d,(450,y,856,y+63),(*c,245),None,14);txt(d,(475,y+15),a,17,BG1,True);txt(d,(735,y+17),b,15,BG1)
  # arrows separate
  for y,c in [(325,TEAL),(407,ORANGE),(489,GOLD)]:
   line(d,[(300,y),(395,y)],c,3);d.polygon([(395,y-7),(409,y),(395,y+7)],fill=c)
  # storage
  rr(d,(980,300,1200,476),(14,57,68,235),(117,180,175,100),20);txt(d,(1090,344),'MySQL',25,WHITE,True,anchor='mm');txt(d,(1090,384),'données REST',15,MUTED,anchor='mm')
  line(d,[(896,325),(971,325)],TEAL,3);d.polygon([(971,318),(984,325),(971,332)],fill=TEAL)
  txt(d,(68,605),'REST et SOAP sont indépendants. Le catalogue est consulté via sa ressource REST.',17,MINT,True)
 elif idx==4:
  txt(d,(70,54),'PLACE À LA DÉMONSTRATION',16,TEAL,True);txt(d,(70,92),'Voyons PetCare en action',44,WHITE,True)
  txt(d,(72,158),'Un exemple concret, de la saisie à la réponse du service',22,MUTED)
  # mock web app left
  rr(d,(74,243,748,584),(246,250,249,255),(125,180,175,110),20)
  rr(d,(74,243,748,290),(8,43,54,255),None,20);d.rectangle((74,266,748,290),fill=(8,43,54,255));txt(d,(105,258),'PetCare',20,WHITE,True);txt(d,(618,260),'Espace vétérinaire',14,MINT,True)
  txt(d,(108,321),'Ajouter un animal',23,BG1,True)
  for i,(lab,val) in enumerate([('Nom','Milo'),('Espèce','Chat'),('Âge','2')]):
   y=371+i*55;txt(d,(108,y),lab,14,(84,119,124),True);rr(d,(208,y-4,510,y+34),(255,255,255,255),(210,226,224,255),8);txt(d,(224,y+4),val,15,BG1)
  rr(d,(548,368,704,410),(*TEAL,255),None,10);txt(d,(626,389),'Enregistrer',15,WHITE,True,anchor='mm')
  txt(d,(548,448),'Animal ajouté',14,(44,139,100),True)
  # transition path at right
  steps=[('01','Créer un animal',TEAL),('02','Enregistrer via REST',BLUE),('03','Consulter la réponse',ORANGE)]
  for i,(n,cap,c) in enumerate(steps):
   y=292+i*95;d.ellipse((842,y,890,y+48),fill=(*c,255));txt(d,(866,y+24),n,14,BG1,True,anchor='mm');txt(d,(916,y+4),cap,20,WHITE,True)
   if i<2:line(d,[(866,y+50),(866,y+84)],(133,191,182,130),3)
  rr(d,(841,590,1205,651),(22,184,169,45),(22,184,169,135),20)
  txt(d,(1023,621),'DÉBUTONS LA DÉMO',18,MINT,True,anchor='mm')
 return im

# 5 scenes x 4 seconds, soft crossfades between sections.
N=5*4*FPS; fade=12
for frame in range(N):
 t=frame/FPS;idx=min(4,int(t//4));local=(t-idx*4)/4
 cur=scene(t,idx)
 # Gentle opacity ramp at each scene edge (a true fade-through, all text remains readable).
 opacity=ease(min(1,local*4, (1-local)*4))
 if idx>0 and local<.12:
  prev=scene(t-4,idx-1);cur=Image.blend(prev,cur,ease(local/.12))
 if idx<4 and local>.88:
  nxt=scene(t+4,idx+1);cur=Image.blend(cur,nxt,ease((local-.88)/.12))
 cur.save(f'{TMP}/frame-{frame:04d}.png',compress_level=1)
cmd=[r'C:\Program Files\BlueStacks_nxt\ffmpeg.exe','-y','-framerate',str(FPS),'-i',f'{TMP}/frame-%04d.png','-c:v','libopenh264','-b:v','3000k','-pix_fmt','yuv420p','-movflags','+faststart','-an',OUT]
subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print(OUT,os.path.getsize(OUT),'bytes',N,'frames',f'{N/FPS:.1f}s silent')

