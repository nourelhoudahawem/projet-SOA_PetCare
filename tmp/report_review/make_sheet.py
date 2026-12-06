from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont
folder=Path(r'C:\Users\ASUS TUF\Desktop\petcare captures')
files=sorted([p for p in folder.iterdir() if p.suffix.lower() in {'.png','.jpg','.jpeg'}], key=lambda p:p.name.lower())
W,H=390,245
font=ImageFont.load_default()
for chunk_idx in range((len(files)+11)//12):
    group=files[chunk_idx*12:(chunk_idx+1)*12]
    sheet=Image.new('RGB',(4*W,3*H),(244,246,248))
    draw=ImageDraw.Draw(sheet)
    for i,p in enumerate(group):
        im=Image.open(p).convert('RGB')
        im.thumbnail((W-12,H-44))
        x=(i%4)*W+(W-im.width)//2
        y=(i//4)*H+6
        sheet.paste(im,(x,y))
        label=p.name
        if len(label)>49: label=label[:46]+'...'
        draw.text(((i%4)*W+8,(i//4)*H+H-31),label,fill=(20,30,40),font=font)
    out=Path('tmp/report_review')/f'captures-{chunk_idx+1}.jpg'
    sheet.save(out,quality=88)
    print(out)
print('TOTAL',len(files))
