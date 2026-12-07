from docx import Document
import re
path=r'C:\Users\ADMIN\Downloads\Java_BAO_CAO_USECASE_CAP_NHAT.docx'
updates={
'Hình 2.1. Sơ đồ Use Case Game Rắn săn mồi trên Console':20,
'Hình 2.2. Sơ đồ lớp đề xuất':24,
'Hình 2.3. Sơ đồ phân rã chức năng chương trình':26,
'Hình 2.4. Sơ đồ thuật toán một nhịp trò chơi':27,
'Hình 2.5. Sơ đồ luồng hoạt động tổng thể':28,
'Hình 3.1. Ví dụ bàn chơi dạng ký tự trong Console':30,
'Hình 3.2. Ảnh chụp sản phẩm Game Rắn săn mồi trên Console':32,
'Bảng 1.1. Mục tiêu và tiêu chí hoàn thành đề tài':15,
'Bảng 2.1. Đặc tả chức năng':19,
'Bảng 2.2. Yêu cầu phi chức năng':22,
'Bảng 2.3. Biểu diễn trạng thái và cấu trúc dữ liệu':23,
'Bảng 3.1. Môi trường phát triển đề xuất':29,
'Bảng 3.2. Ma trận trường hợp kiểm thử':32,
}
d=Document(path); done=[]
for p in d.paragraphs:
    t=p.text.strip()
    for title,page in updates.items():
        if t.startswith(title+'\t'):
            for r in p.runs:
                if '\t' in r.text:
                    r.text=re.sub(r'\t\d+$', '\t'+str(page), r.text)
            done.append((title,page))
            break
if len(done)!=len(updates): raise SystemExit(f'Expected {len(updates)} index rows, updated {len(done)}')
d.save(path)
print('Updated',len(done),'figure and table index page references.')
