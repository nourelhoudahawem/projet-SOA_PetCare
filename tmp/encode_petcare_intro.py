import cv2, os
src='tmp/petcare_intro_frames';out='output/presentation/PetCare-Introduction-Demo-Sans-Son.mp4'
writer=cv2.VideoWriter(out,cv2.VideoWriter_fourcc(*'mp4v'),24,(1280,720))
if not writer.isOpened(): raise SystemExit('OpenCV MP4 encoder unavailable')
for i in range(480):
 p=f'{src}/frame-{i:04d}.png'; frame=cv2.imread(p)
 if frame is None: raise SystemExit(f'Cannot read {p}')
 writer.write(frame)
writer.release()
print(out,os.path.getsize(out),'bytes; 20s; silent; MP4V')
