from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
root=Path('qa_render');imgs=sorted(root.glob('finalall-*.png'),key=lambda p:int(p.stem.rsplit('-',1)[1]))
font=ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf',18)
for start in range(0,len(imgs),8):
 group=imgs[start:start+8];sheet=Image.new('RGB',(1120,780),'white');d=ImageDraw.Draw(sheet)
 for i,p in enumerate(group):
  im=Image.open(p).convert('RGB');im.thumbnail((260,355));x=(i%4)*280+10;y=(i//4)*390+24;sheet.paste(im,(x,y));d.text((x,y-20),f'Page {int(p.stem.rsplit("-",1)[1])}',font=font,fill='black')
 sheet.save(root/f'finalcontact-{start//8+1}.png')
