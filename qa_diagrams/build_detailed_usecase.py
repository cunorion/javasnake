from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=1900,1420;im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
fd=Path(r'C:\Windows\Fonts'); regular=ImageFont.truetype(str(fd/'times.ttf'),38); bold=ImageFont.truetype(str(fd/'timesbd.ttf'),32); titlefont=ImageFont.truetype(str(fd/'timesbd.ttf'),38); small=ImageFont.truetype(str(fd/'times.ttf'),22)
black=(0,0,0);pale=(248,248,248)
def center_text(text,box,font,fill=black,spacing=5):
 x1,y1,x2,y2=box;b=d.multiline_textbbox((0,0),text,font=font,spacing=spacing,align='center');tw,th=b[2]-b[0],b[3]-b[1];d.multiline_text(((x1+x2-tw)/2,(y1+y2-th)/2-b[1]),text,font=font,fill=fill,spacing=spacing,align='center')
def head(a,b,size=18):
 import math
 x1,y1=a;x2,y2=b;t=math.atan2(y2-y1,x2-x1);d.polygon([(x2,y2),(x2-size*math.cos(t-.45),y2-size*math.sin(t-.45)),(x2-size*math.cos(t+.45),y2-size*math.sin(t+.45))],fill=black)
def line(points,w=3,arrow=False,dashed=False):
 import math
 if not dashed:d.line(points,fill=black,width=w,joint='curve')
 else:
  for (x1,y1),(x2,y2) in zip(points,points[1:]):
   dx=x2-x1;dy=y2-y1;le=math.hypot(dx,dy)
   if not le:continue
   ux,uy=dx/le,dy/le;pos=0;stop=le-(20 if arrow and (x2,y2)==points[-1] else 0)
   while pos<stop:
    end=min(pos+14,stop);d.line((x1+ux*pos,y1+uy*pos,x1+ux*end,y1+uy*end),fill=black,width=w);pos=end+9
 if arrow:head(points[-2],points[-1],20)
center_text('SƠ ĐỒ USE CASE – GAME RẮN SĂN MỒI',(180,20,1720,95),titlefont)
d.rounded_rectangle((315,135,1605,1315),radius=18,outline=black,width=4,fill='white')
center_text('HỆ THỐNG GAME SNAKE TRÊN CONSOLE',(345,145,1575,210),bold)
cy=[290,475,660,845,1030,1215]
left=['UC-01 | Khởi động\nván mới','UC-02 | Điều khiển rắn','UC-03 | Cập nhật bàn\nHiển thị điểm, cấp độ','UC-04 | Ăn mồi','UC-05 | Kết thúc ván','UC-06 | Chơi lại\nhoặc thoát']
right=['Khởi tạo rắn, hướng,\nmồi và điểm','Nhận phím tức thời;\nchặn quay ngược','Kiểm tra va chạm\ntường và thân','Tăng chiều dài, cộng điểm,\nsinh mồi','Hiện điểm cuối và\ntop 3 điểm cao','Lưu/đọc 3 điểm cao nhất']
for y,s in zip(cy,left):
 box=(480,y-57,900,y+57);d.ellipse(box,outline=black,width=3,fill=pale);center_text(s,box,regular)
for y,s in zip(cy,right):
 box=(1050,y-57,1510,y+57);d.ellipse(box,outline=black,width=3,fill=pale);center_text(s,box,regular)
# Player actor and non-directed associations.
hx,hy=160,590;d.ellipse((hx-25,hy-25,hx+25,hy+25),outline=black,width=4);line([(hx,hy+25),(hx,hy+115)],4);line([(hx-58,hy+55),(hx+58,hy+55)],4);line([(hx,hy+115),(hx-48,hy+185)],4);line([(hx,hy+115),(hx+48,hy+185)],4);center_text('Người chơi',(45,hy+195,275,hy+245),regular)
line([(hx+58,hy+55),(280,hy+55)],3)
line([(280,cy[0]),(280,cy[-1])],3)
for i in range(6):line([(280,cy[i]),(480,cy[i])],3)
# File-system actor.
fx,fy=1740,1000;d.ellipse((fx-24,fy-24,fx+24,fy+24),outline=black,width=4);line([(fx,fy+24),(fx,fy+105)],4);line([(fx-50,fy+50),(fx+50,fy+50)],4);line([(fx,fy+105),(fx-40,fy+165)],4);line([(fx,fy+105),(fx+40,fy+165)],4);center_text('Hệ thống tệp\n(scores.txt)',(1600,fy+175,1890,fy+250),regular);line([(1510,cy[5]),(1630,cy[5]),(1630,fy+50),(fx-50,fy+50)],3)
# Includes for mandatory behavior.
for i in range(5):
 line([(900,cy[i]),(1050,cy[i])],3,arrow=True,dashed=True)
 center_text('«include»',(904,cy[i]-48,1046,cy[i]-17),small)
# Eating food extends normal movement; the relation terminates at the base use case edge.
line([(690,788),(690,717)],3,arrow=True,dashed=True)
center_text('«extend»\n[đầu chạm mồi]',(710,718,985,787),small,spacing=2)
# Ending a game includes an attempt to update the top-three file.
line([(900,cy[4]),(1050,cy[5])],3,arrow=True,dashed=True)
center_text('«include»',(971,1082,1044,1120),ImageFont.truetype(str(fd/'times.ttf'),18))
# Legend.
line([(350,1360),(430,1360)],3);center_text('Liên kết tác nhân',(435,1336,650,1385),small)
line([(690,1360),(775,1360)],3,arrow=True,dashed=True);center_text('«include» chức năng bắt buộc',(780,1336,1135,1385),small)
line([(1170,1360),(1255,1360)],3,arrow=True,dashed=True);center_text('«extend» chức năng theo điều kiện',(1260,1336,1770,1385),small)
out=Path(r'D:\Code\snake-console-java\qa_diagrams\usecase_snake_detailed.png');im.save(out,dpi=(300,300));print(out,im.size)
