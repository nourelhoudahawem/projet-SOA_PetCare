import cv2
from PIL import Image,ImageDraw
cap=cv2.VideoCapture('output/presentation/PetCare-Introduction-Demo-Sans-Son.mp4'); times=[1,5,9,13,17,19];imgs=[]
for t in times:
 cap.set(cv2.CAP_PROP_POS_MSEC,t*1000);ok,f=cap.read();
 if not ok:continue
 f=cv2.cvtColor(f,cv2.COLOR_BGR2RGB);imgs.append((t,Image.fromarray(f).resize((640,360))))
cap.release();sheet=Image.new('RGB',(1280,1080),'#102f36');d=ImageDraw.Draw(sheet)
for i,(t,im) in enumerate(imgs):
 x=(i%2)*640;y=(i//2)*360;sheet.paste(im,(x,y));d.rectangle((x,y,x+45,y+28),fill='#092b35');d.text((x+10,y+6),f'{t}s',fill='white')
sheet.save('tmp/petcare_intro_review.jpg',quality=92)
