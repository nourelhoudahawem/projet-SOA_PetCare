from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np, math, os
W,H=1920,1080
out='output/presentation/PetCare-Carte-Introduction.png'
os.makedirs(os.path.dirname(out),exist_ok=True)
# deep teal gradient background
Y,X=np.mgrid[0:H,0:W]; u=np.clip((X/W*.56+Y/H*.44),0,1)[...,None]
a=np.array([7,35,46],dtype=np.float32);b=np.array([12,66,73],dtype=np.float32)
arr=(a*(1-u)+b*u).astype('uint8'); im=Image.fromarray(arr,'RGB')
# soft ambient glow layer
shine=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(shine)
sd.ellipse((1130,-190,2100,780),fill=(20,177,160,30));shine=shine.filter(ImageFilter.GaussianBlur(90));im=Image.alpha_composite(im.convert('RGBA'),shine)
d=ImageDraw.Draw(im,'RGBA')
# quiet technical grid
for x in range(50,W,80):d.line((x,0,x,H),fill=(20,57,64,255),width=1)
for y in range(40,H,80):d.line((0,y,W,y),fill=(20,57,64,255),width=1)
# tiny orbiting dots
for i in range(36):
 x=(i*173+71)%W;y=(i*97+37)%H;r=2+(i%3)
 d.ellipse((x-r,y-r,x+r,y+r),fill=(35,90,88,255))
def font(name,size):
 paths={'bold':'C:/Windows/Fonts/segoeuib.ttf','reg':'C:/Windows/Fonts/segoeui.ttf','serif':'C:/Windows/Fonts/cambria.ttc'}
 try:return ImageFont.truetype(paths[name],size)
 except:return ImageFont.load_default()
def text(x,y,s,size,fill,bold=False,serif=False):d.text((x,y),s,font=font('serif' if serif else ('bold' if bold else 'reg'),size),fill=fill)
# left title content
text(100,92,'LSI3  ·  ARCHITECTURE SOA',24,(34,210,190,255),True)
# small teal accent
r=ImageDraw.Draw(im,'RGBA');r.rounded_rectangle((101,166,175,174),radius=4,fill=(27,188,173,255))
text(96,207,'PetCare',112,(248,251,249,255),True,True)
text(104,348,'Application de gestion d’une',43,(179,222,215,255))
text(104,404,'clinique vétérinaire',43,(179,222,215,255))
# idea card
r.rounded_rectangle((96,516,1000,748),radius=24,fill=(10,50,59,255),outline=(66,108,112,255),width=2)
text(130,550,'L’IDÉE DU PROJET',22,(37,212,190,255),True)
text(130,602,'Réunir les dossiers des propriétaires et de leurs animaux,',27,(241,248,246,255))
text(130,647,'organiser les rendez-vous et vaccinations, et faciliter',27,(241,248,246,255))
text(130,692,'le calcul des rappels vaccinaux.',27,(241,248,246,255))
# authors block
text(104,818,'PROJET RÉALISÉ PAR',19,(131,177,178,255),True)
text(104,859,'Nour Elhouda Hawem',29,(245,250,248,255),True)
text(104,906,'Mariem Hammouda',29,(245,250,248,255),True)
# bottom divider and course label
r.line((104,984,997,984),fill=(144,188,184,65),width=2)
text(104,1008,'Faculté des Sciences de Sfax  ·  LSI3',20,(145,187,185,255))
# right-side network diagram
cx,cy=1450,540
# orbit rings
for rad in (190,290):r.ellipse((cx-rad,cy-rad,cx+rad,cy+rad),outline=((30,82,86,255) if rad==290 else (33,96,98,255)),width=3)
# central medallion glow
glow=Image.new('RGBA',(W,H),(0,0,0,0));gd=ImageDraw.Draw(glow);gd.ellipse((cx-124,cy-124,cx+124,cy+124),fill=(22,185,169,44));glow=glow.filter(ImageFilter.GaussianBlur(30));im=Image.alpha_composite(im,glow);r=ImageDraw.Draw(im,'RGBA')
r.ellipse((cx-96,cy-96,cx+96,cy+96),fill=(18,157,148,255),outline=(117,228,210,180),width=3)
# paw central
ink=(238,251,247,255)
r.ellipse((cx-30,cy-2,cx+30,cy+50),fill=ink)
for ox,oy,rr in [(-35,-28,15),(-12,-52,16),(14,-52,16),(37,-27,15)]:r.ellipse((cx+ox-rr,cy+oy-rr,cx+ox+rr,cy+oy+rr),fill=ink)
# satellite nodes and simple symbols
nodes=[(cx,cy-290,'PROPRIÉTAIRES',(21,181,166,255),'owner'),(cx+290,cy,'ANIMAUX',(247,124,91,255),'paw'),(cx,cy+290,'RENDEZ-VOUS',(247,187,73,255),'calendar'),(cx-290,cy,'VACCINATIONS',(74,164,222,255),'vaccine')]
for nx,ny,label,c,kind in nodes:
 # connectors towards center
 dx=cx-nx;dy=cy-ny;dist=math.hypot(dx,dy);start=(nx+dx/dist*54,ny+dy/dist*54);end=(cx-dx/dist*108,cy-dy/dist*108)
 r.line((start,end),fill=(87,145,139,255),width=3)
 r.ellipse((nx-53,ny-53,nx+53,ny+53),fill=c,outline=(240,252,247,140),width=3)
 dark=(7,48,58,255)
 if kind=='paw':
  r.ellipse((nx-14,ny-4,nx+14,ny+21),fill=dark)
  for ox,oy,rr in [(-15,-15,7),(-5,-26,7),(7,-25,7),(17,-14,7)]:r.ellipse((nx+ox-rr,ny+oy-rr,nx+ox+rr,ny+oy+rr),fill=dark)
 elif kind=='calendar':
  r.rounded_rectangle((nx-23,ny-23,nx+23,ny+23),radius=6,outline=dark,width=4);r.line((nx-21,ny-8,nx+21,ny-8),fill=dark,width=4);r.line((nx-10,ny-29,nx-10,ny-17),fill=dark,width=4);r.line((nx+10,ny-29,nx+10,ny-17),fill=dark,width=4);r.line((nx-11,ny+6,nx-3,ny+14,nx+13,ny-3),fill=dark,width=4)
 elif kind=='vaccine':
  r.line((nx-21,ny+20,nx+18,ny-19),fill=dark,width=9);r.line((nx-26,ny+11,nx-11,ny+26),fill=dark,width=4);r.line((nx+10,ny-27,nx+26,ny-11),fill=dark,width=4);r.line((nx-3,ny+2,nx+7,ny+12),fill=dark,width=4)
 else:
  r.ellipse((nx-17,ny-20,nx-1,ny-4),fill=dark);r.ellipse((nx+5,ny-17,nx+18,ny-4),fill=dark);r.arc((nx-27,ny-3,nx+5,ny+26),180,350,fill=dark,width=6);r.arc((nx+1,ny-3,nx+27,ny+24),185,350,fill=dark,width=6)
 # label centered below node, except top above node
 if ny<cy:y=ny-91
 elif ny>cy:y=ny+69
 else:y=ny+72
 f=font('bold',19);bbox=r.textbbox((0,0),label,font=f);tw=bbox[2]-bbox[0];r.text((nx-tw/2,y),label,font=f,fill=(232,246,242,255))
# project tag on illustration side
r.rounded_rectangle((1251,978,1685,1030),radius=22,fill=(22,184,169,28),outline=(22,184,169,90),width=2)
f=font('bold',18);s='PROPRIÉTAIRES  ·  ANIMAUX  ·  SUIVI';tw=r.textbbox((0,0),s,font=f)[2];r.text((1468-tw/2,993),s,font=f,fill=(156,220,210,255))
im.convert('RGB').save(out,optimize=True)
print(out,os.path.getsize(out),'bytes',im.size)

