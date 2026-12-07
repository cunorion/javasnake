from docx import Document
from docx.shared import Pt, RGBColor
from pathlib import Path
import re
p=Path(r'C:\Users\ADMIN\Downloads\Java_BAO_CAO_USECASE_CAP_NHAT.docx'); d=Document(p)
# Cover metadata and acknowledgement.
cover=d.tables[0]
cell=cover.cell(1,1); cell.text=''
r=cell.paragraphs[0].add_run('TRẦN XUÂN HÒA'); r.font.name='Times New Roman'; r.font.size=Pt(14); r.font.bold=True; r.font.color.rgb=RGBColor(0,0,0)
for para in d.paragraphs:
    if 'Thầy Hoàng Xuân Hiển' in para.text:
        para.text=para.text.replace('Thầy Hoàng Xuân Hiển','Thầy Trần Xuân Hòa')
        break
# Keep one clear course label on the cover, followed by the project title.
for para in list(d.paragraphs):
    if para.text.strip()=='MÔN LẬP TRÌNH JAVA' and para._p.getprevious() is not None:
        prev=''.join(para._p.getprevious().itertext()).strip()
        if prev=='ĐỀ TÀI':
            para._p.getparent().remove(para._p)
            break
for row in cover.rows:
    if row.cells[0].text.strip()=='Khóa':
        for run in row.cells[1].paragraphs[0].runs:
            run.text=run.text.replace('2024-2029','2024–2029')
# Update report statements to match the runnable project and its no-Enter PowerShell key bridge.
replacements={
'Báo cáo trình bày từ yêu cầu đến thiết kế và một phương án mã nguồn tham chiếu bằng Java tiêu chuẩn. Để hoạt động trên Console phổ thông mà không phụ thuộc thư viện bắt phím toàn cục, phương án chọn WASD có xác nhận Enter; luồng nhập riêng nhận lệnh trong khi vòng lặp trò chơi tiếp tục cập nhật. Bắt phím mũi tên tức thời được phân tích như hướng nâng cấp vì phụ thuộc chế độ bàn phím của hệ điều hành và thư viện ngoài.':'Báo cáo trình bày yêu cầu, thiết kế và phương án triển khai bằng Java tiêu chuẩn. Khi chạy qua run.bat, cầu nối PowerShell nhận WASD hoặc phím mũi tên ngay khi nhấn và chuyển lệnh vào luồng nhập Java; người chơi không cần nhấn Enter. Chạy trực tiếp lớp Java không qua launcher có thể dùng đầu vào theo dòng và cần Enter.',
'Mục tiêu là thiết kế phiên bản Snake cổ điển bằng Java, hiển thị khung bằng ký tự, điều khiển WASD có Enter, rắn di chuyển theo nhịp liên tục, thức ăn xuất hiện ngẫu nhiên ở ô trống, điểm được cập nhật khi ăn và ván chơi kết thúc khi va chạm tường hoặc thân. Khi kết thúc, chương trình thông báo điểm cuối cùng.':'Mục tiêu là xây dựng Snake cổ điển bằng Java trên Console: vẽ khung và trạng thái bằng ký tự; nhận WASD hoặc phím mũi tên tức thời qua launcher; cho rắn di chuyển theo nhịp; sinh thức ăn ở ô trống; cập nhật chiều dài, điểm và tốc độ; kết thúc khi va chạm; đồng thời lưu ba điểm cao nhất.',
'Phạm vi gồm một người chơi, một bàn cố định, tốc độ cố định, điều khiển WASD kèm Enter, điểm theo số mồi, sinh mồi ngẫu nhiên và kết thúc theo va chạm. Không bao gồm âm thanh, giao diện Swing/JavaFX, nhiều cấp độ, lưu điểm cao hay kết nối mạng.':'Phạm vi gồm một người chơi, bàn cố định, điều khiển WASD/phím mũi tên tức thời qua run.bat, sinh mồi ngẫu nhiên, tính điểm, tăng tốc theo số mồi, kết thúc theo va chạm và lưu ba điểm cao nhất. Không gồm âm thanh, Swing/JavaFX hoặc kết nối mạng.',
'Mã tham chiếu dùng LinkedList, java.awt.Point chỉ như kiểu tọa độ (không tạo giao diện đồ họa), Random, BufferedReader, InputStreamReader và Thread. Có thể thay Point bằng Cell tự định nghĩa để tránh dùng gói AWT.':'Mã Java dùng LinkedList, java.awt.Point làm kiểu tọa độ (không tạo giao diện đồ họa), Random, BufferedReader, InputStreamReader và Thread. Launcher PowerShell đọc từng phím tức thời rồi gửi lệnh theo dòng vào BufferedReader; có thể thay Point bằng Cell tự định nghĩa để tránh dùng gói AWT.',
'Bắt phím mũi tên cần terminal raw/cbreak, giải mã chuỗi escape hoặc thư viện như JNativeHook. Thư viện hook có thể cần quyền bàn phím và cấu hình theo hệ điều hành. Không nên tuyên bố hỗ trợ mũi tên nếu chưa triển khai bộ đọc tương ứng.':'Trong sản phẩm, run.bat dùng Console.KeyAvailable và Console.ReadKey() của PowerShell để nhận cả WASD lẫn phím mũi tên mà không cần Enter hoặc thư viện ngoài. JNativeHook là một phương án khác nếu muốn bắt phím toàn cục từ Java, nhưng không được dùng trong bản này.',
'Đầu vào dạng dòng cần nhấn Enter; ANSI không giống nhau ở mọi terminal; hướng lưu mới nhất có thể ghi đè lệnh nhập nhanh; sinh mồi thử ngẫu nhiên tốn hơn khi gần đầy nếu không kiểm tra trạng thái kín.':'Khi chạy trực tiếp lớp Java, đầu vào dạng dòng cần Enter; run.bat nhận phím tức thời. ANSI không giống nhau ở mọi terminal; hướng mới nhất có thể ghi đè lệnh nhập nhanh; sinh mồi thử ngẫu nhiên tốn hơn khi gần đầy nếu không kiểm tra trạng thái kín.',
'Báo cáo phân tích Snake trên Console, xây dựng kiến trúc, mô tả LinkedList<Point>, mảng hai chiều, Game Loop, lệnh WASD + Enter, sinh mồi, tính điểm, va chạm và kết thúc. Phụ lục cung cấp mã nguồn tham chiếu đồng nhất với giải thích. Ma trận kiểm thử xác định chức năng và trường hợp biên cần xác nhận.':'Báo cáo phân tích Snake trên Console, xây dựng kiến trúc, mô tả LinkedList<Point>, mảng hai chiều, Game Loop, điều khiển WASD/phím mũi tên không cần Enter qua launcher, sinh mồi, tính điểm, tăng tốc, lưu điểm cao, va chạm và kết thúc. Phụ lục cung cấp mã Java tham chiếu; ma trận kiểm thử ghi rõ các trường hợp cần xác nhận.'
}
changed=[]
for para in d.paragraphs:
    old=para.text
    if old in replacements:
        para.text=replacements[old]; changed.append(old[:55])
# Update the displayed prompt in the reference source and keyboard/test descriptions.
for para in d.paragraphs:
    if 'W/A/S/D rồi Enter | Q rồi Enter để thoát' in para.text:
        para.text=para.text.replace('W/A/S/D rồi Enter | Q rồi Enter để thoát','W/A/S/D hoặc phím mũi tên | Q để thoát')
for table in d.tables:
    for row in table.rows:
        for cell in row.cells:
            text=cell.text.strip()
            new=None
            if text=='W/A/S/D + Enter hoặc Q.': new='W/A/S/D hoặc phím mũi tên; Q để thoát, không cần Enter qua launcher.'
            elif text=='W/A/S/D + Enter; Q để thoát': new='W/A/S/D hoặc phím mũi tên; Q để thoát, không cần Enter qua launcher.'
            elif text=='Nhập từng W/A/S/D + Enter.': new='Nhấn W/A/S/D hoặc phím mũi tên; hướng áp dụng ở nhịp kế.'
            elif text=='Lệnh nhập, hướng trước/sau, có nhấn Enter': new='Lệnh và thời điểm nhận phím; xác nhận không cần Enter qua launcher.'
            if new is not None:
                cell.text=new
                for para in cell.paragraphs:
                    for run in para.runs:
                        run.font.name='Times New Roman';run.font.color.rgb=RGBColor(0,0,0)
# Normalize replaced prose runs without changing paragraph layout or size.
for para in d.paragraphs:
    if para.text in replacements.values() or any(x in para.text for x in ('W/A/S/D hoặc phím mũi tên','Console.KeyAvailable')):
        for run in para.runs:
            if run.text: run.font.name='Times New Roman';run.font.color.rgb=RGBColor(0,0,0)
d.save(p)
print('Corrected instructor identity and report input/scope wording; updated',len(changed),'paragraphs.')
