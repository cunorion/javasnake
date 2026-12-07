from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math

W,H=1800,1270
im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
fontdir=Path(r'C:\Windows\Fonts')
regular=ImageFont.truetype(str(fontdir/'times.ttf'),36)
bold=ImageFont.truetype(str(fontdir/'timesbd.ttf'),34)
small=ImageFont.truetype(str(fontdir/'times.ttf'),22)
black=(0,0,0);fill=(248,248,248)
def center(text,box,font=regular,spacing=4):
    x1,y1,x2,y2=box
    bb=d.multiline_textbbox((0,0),text,font=font,spacing=spacing,align='center')
    tw,th=bb[2]-bb[0],bb[3]-bb[1]
    d.multiline_text(((x1+x2-tw)/2,(y1+y2-th)/2-bb[1]),text,font=font,fill=black,spacing=spacing,align='center')
def arrow(a,b,dashed=False):
    pts=[a,b]
    if dashed:
        x1,y1=a;x2,y2=b;dx=x2-x1;dy=y2-y1;length=math.hypot(dx,dy);ux=dx/length;uy=dy/length;pos=0
        while pos<length-16:
            end=min(pos+13,length-16);d.line((x1+ux*pos,y1+uy*pos,x1+ux*end,y1+uy*end),fill=black,width=3);pos=end+8
    else:d.line(pts,fill=black,width=3)
    x1,y1=a;x2,y2=b;theta=math.atan2(y2-y1,x2-x1);s=17
    d.polygon([(x2,y2),(x2-s*math.cos(theta-.45),y2-s*math.sin(theta-.45)),(x2-s*math.cos(theta+.45),y2-s*math.sin(theta+.45))],fill=black)
def line(points,w=3):d.line(points,fill=black,width=w,joint='curve')

center('SƠ ĐỒ USE CASE – GAME RẮN SĂN MỒI',(150,15,1650,80),bold)
d.rounded_rectangle((300,105,1500,1155),radius=20,outline=black,width=4,fill='white')
center('HỆ THỐNG GAME SNAKE TRÊN CONSOLE',(330,115,1470,175),bold)
primary=[(260,'UC-01 | Khởi động\nván mới'),(500,'UC-02 | Chơi và\nđiều khiển rắn'),(740,'UC-03 | Xem kết quả\nvà điểm cao'),(980,'UC-04 | Chơi lại\nhoặc thoát')]
subs=[(260,'Khởi tạo rắn, bàn,\nhướng và mồi'),(430,'Nhận và kiểm tra\nhướng điều khiển'),(590,'Di chuyển, kiểm tra\nva chạm'),(750,'Ăn mồi, tăng thân\nvà cộng điểm'),(930,'Lưu tối đa ba điểm\ntrong scores.txt')]
for y,label in primary:
    box=(440,y-66,850,y+66);d.ellipse(box,outline=black,width=3,fill=fill);center(label,box,bold)
for y,label in subs:
    box=(1000,y-50,1410,y+50);d.ellipse(box,outline=black,width=3,fill=fill);center(label,box,regular)
# Player actor and orthogonal association bus.
hx,hy=125,590;d.ellipse((hx-23,hy-145,hx+23,hy-99),outline=black,width=4)
line([(hx,hy-99),(hx,hy+10)],4);line([(hx-52,hy-57),(hx+52,hy-57)],4);line([(hx,hy+10),(hx-43,hy+78)],4);line([(hx,hy+10),(hx+43,hy+78)],4)
center('Người chơi',(35,hy+83,220,hy+128),regular)
line([(hx+52,hy-57),(260,hy-57)])
line([(260,primary[0][0]),(260,primary[-1][0])])
for y,_ in primary:line([(260,y),(440,y)])
# Included behaviors and conditional extension.
for src,dst,labelbox in [
    (primary[0][0],subs[0][0],(870,226,985,255)),
    (primary[1][0],subs[1][0],(875,405,990,435)),
    (primary[1][0],subs[2][0],(875,555,990,585)),
    (primary[2][0],subs[4][0],(875,830,990,860))]:
    arrow((850,src),(1000,dst),True);center('«include»',labelbox,small)
# Eating food is a conditional behavior during movement.
arrow((1000,subs[3][0]),(1000,subs[2][0]),True)
center('«extend»\n[khi chạm mồi]',(920,640,1025,700),small)
# File system actor participates in persistence only.
fx,fy=1660,1010;d.ellipse((fx-23,fy-80,fx+23,fy-34),outline=black,width=4)
line([(fx,fy-34),(fx,fy+50)],4);line([(fx-49,fy-8),(fx+49,fy-8)],4);line([(fx,fy+50),(fx-39,fy+112)],4);line([(fx,fy+50),(fx+39,fy+112)],4)
center('Hệ thống tệp',(1560,fy+120,1760,fy+165),regular)
line([(1410,subs[4][0]),(1590,subs[4][0]),(1590,fy-8),(fx-49,fy-8)])
# Legend
line([(350,1215),(430,1215)],3);center('Liên kết tác nhân',(435,1195,630,1238),small)
arrow((665,1215),(750,1215),True);center('«include» bước bắt buộc',(755,1195,1050,1238),small)
arrow((1080,1215),(1165,1215),True);center('«extend» nhánh có điều kiện',(1170,1195,1510,1238),small)
out=Path(r'D:\Code\snake-console-java\qa_diagrams\usecase_snake_reviewed.png')
im.save(out,dpi=(300,300));print(out)
