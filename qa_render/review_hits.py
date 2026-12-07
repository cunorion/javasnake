from docx import Document
p=r'C:\Users\ADMIN\Downloads\BAO_CAO_CHUYEN_DE_LAP_TRINH_JAVA_SNAKE.docx'
d=Document(p)
for i,x in enumerate(d.paragraphs):
 t=x.text.strip()
 if any(k in t.lower() for k in ['tốc độ','toc do','chưa','biên dịch','bảng 5.1','java tiêu chuẩn','dự kiến','khẳng định','hướng phát triển','spawnfood','phụ lục a','tài liệu tham khảo','level','cap do','điều khiển','bàn kín','độ phức tạp','phức tạp','thử nghiệm','kiểm thử']): print(f'P{i:04d} [{x.style.name}] {t}')
