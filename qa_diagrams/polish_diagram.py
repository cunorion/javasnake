from pathlib import Path
p=Path('qa_diagrams/build_detailed_usecase.py')
s=p.read_text(encoding='utf-8')
s=s.replace("line([(hx+58,hy+55),(255,hy+55)],3)\nfor i in (0,1,2,4,5):line([(255,hy+55),(480,cy[i])],3)","line([(hx+58,hy+55),(280,hy+55)],3)\nline([(280,cy[0]),(280,cy[-1])],3)\nfor i in range(6):line([(280,cy[i]),(480,cy[i])],3)")
s=s.replace("center_text('Hệ thống tệp\\n(scores.txt)',(1600,fy+175,1890,fy+250),regular);line([(1510,cy[5]),(1685,cy[5]),(1685,fy+50),(fx-50,fy+50)],3)","center_text('Hệ thống tệp\\n(scores.txt)',(1600,fy+175,1890,fy+250),regular);line([(1510,cy[5]),(1630,cy[5]),(1630,fy+50),(fx-50,fy+50)],3)")
p.write_text(s,encoding='utf-8')
