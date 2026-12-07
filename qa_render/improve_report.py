from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph
from pathlib import Path
import re

DOC=Path(r'D:\Code\Báo cáo\JAVA SNAKE.docx')
ROOT=Path(r'D:\Code\snake-console-java')
BLACK=RGBColor(0,0,0)
d=Document(DOC)

repl={
'Nhóm chúng em cam đoan báo cáo do các thành viên cùng thực hiện; nội dung được trình bày trung thực theo phạm vi công việc và tài liệu tham khảo. Các kiến thức, API và nguồn tư liệu có sử dụng được ghi nhận trong danh mục tài liệu tham khảo. Mô tả kiểm thử phân biệt rõ trường hợp có minh chứng và trường hợp mới dừng ở kế hoạch; nhóm không khẳng định kết quả chạy thực tế khi chưa có biên bản hoặc ảnh chụp xác nhận.':'Nhóm chúng em cam đoan báo cáo và sản phẩm được nhóm thực hiện trong khuôn khổ học phần. Các tài liệu, API và mã nguồn tham khảo được ghi nhận trong danh mục tài liệu tham khảo; kết quả kiểm thử được trình bày theo đúng minh chứng hiện có.',
'Báo cáo trình bày yêu cầu, thiết kế và phương án triển khai bằng Java tiêu chuẩn. Khi chạy qua run.bat, cầu nối PowerShell nhận WASD hoặc phím mũi tên ngay khi nhấn và chuyển lệnh vào luồng nhập Java; người chơi không cần nhấn Enter. Chạy trực tiếp lớp Java không qua launcher có thể dùng đầu vào theo dòng và cần Enter.':'Báo cáo trình bày yêu cầu, thiết kế và cách triển khai chương trình Java trên Console. Trên Windows, run.bat gọi run.ps1 để nhận WASD hoặc phím mũi tên ngay khi nhấn rồi chuyển lệnh cho chương trình Java; người chơi không cần nhấn Enter. Nếu chạy trực tiếp lớp Java, đầu vào chuẩn được đọc theo dòng.',
'Phạm vi không gồm giao diện đồ họa, lưu bảng xếp hạng hoặc kết nối mạng. Tài liệu tập trung vào logic trò chơi, cấu trúc dữ liệu và mã nguồn. Do tài liệu đầu vào không kèm chương trình chạy hoặc minh chứng, kết quả thực nghiệm được đánh dấu chưa xác nhận thay vì suy diễn.':'Phạm vi gồm trò chơi một người trên bàn cố định, điều khiển qua Console, tăng điểm và cấp độ, bảng điểm cao lưu cục bộ, cùng lựa chọn chơi lại hoặc thoát. Đề tài không triển khai giao diện đồ họa, âm thanh hay kết nối mạng.',
'Mục tiêu là xây dựng Snake cổ điển bằng Java trên Console: vẽ khung và trạng thái bằng ký tự; nhận WASD hoặc phím mũi tên tức thời qua launcher; cho rắn di chuyển theo nhịp; sinh thức ăn ở ô trống; cập nhật chiều dài, điểm và tốc độ; kết thúc khi va chạm; đồng thời lưu ba điểm cao nhất.':'Mục tiêu là xây dựng Snake bằng Java trên Console: hiển thị bàn và điểm; nhận WASD hoặc phím mũi tên tức thời qua launcher; di chuyển theo nhịp; sinh mồi trên ô trống; tăng chiều dài, điểm và cấp độ; kết thúc khi va chạm hoặc dừng chủ động; lưu tối đa ba điểm cao và hỗ trợ chơi lại.',
'Mã Java dùng LinkedList, java.awt.Point làm kiểu tọa độ (không tạo giao diện đồ họa), Random, BufferedReader, InputStreamReader và Thread. Launcher PowerShell đọc từng phím tức thời rồi gửi lệnh theo dòng vào BufferedReader; có thể thay Point bằng Cell tự định nghĩa để tránh dùng gói AWT.':'Dự án hiện được chia thành Direction, GameState, ConsoleInput, ConsoleRenderer, ScoreBoard và SnakeGame trong package vn.edu.epu.snake. GameState dùng LinkedList<Point>, ArrayList<Point> cho tập ô trống, mảng char[][], Random và hàng đợi hướng có tối đa hai lệnh chờ. java.awt.Point chỉ dùng làm tọa độ, không khởi tạo giao diện đồ họa.',
'SnakeGame điều phối vòng đời; Game giữ trạng thái và luật; Direction định nghĩa bốn hướng; Point biểu diễn một ô lưới. Đóng gói giúp score, snake, food và board được thay đổi qua phương thức có kiểm soát. Không cần tạo kế thừa phức tạp; tách lớp chỉ khi tạo ranh giới trách nhiệm có ích.':'Sáu lớp trong package vn.edu.epu.snake tách trách nhiệm: SnakeGame điều phối vòng lặp; GameState quản lý rắn, bàn, mồi và luật; Direction mô hình hóa hướng; ConsoleInput nhận lệnh; ConsoleRenderer hiển thị; ScoreBoard đọc và ghi điểm. Trạng thái được đóng gói trong GameState và truy cập qua các phương thức đồng bộ hoặc bản sao bàn chơi.',
'LinkedList là danh sách liên kết đôi. Với rắn, addFirst và removeLast là O(1); contains cần duyệt n đốt nên O(n). ArrayList truy cập chỉ số O(1), nhưng thêm/xóa đầu thường phải dịch phần tử O(n). LinkedList phù hợp hơn với thao tác đầu/đuôi; ArrayList thuận tiện khi cần truy cập theo chỉ số. Lựa chọn dựa trên mẫu thao tác và tính dễ hiểu.':'LinkedList là danh sách liên kết đôi; thao tác ở hai đầu như getFirst, addFirst và removeLast có chi phí O(1). Truy cập theo chỉ số phải đi qua các nút, nên vòng lặp gọi get(i) nhiều lần có thể thành O(n²). Bản hiện tại dùng mẫu này trong kiểm tra va chạm và dựng phần thân bàn chơi, vì vậy đây là hạn chế hiệu năng cần sửa bằng iterator hoặc for-each. ArrayList có get(i) O(1), nên phù hợp với danh sách ô trống được chọn ngẫu nhiên trong spawnFood(). [2], [3], [10]',
'Bàn chơi dùng char[ROWS][COLS]. board[r][c] là ô trống, đầu rắn, thân hoặc thức ăn. Tọa độ bắt đầu từ 0; vùng hợp lệ thỏa 0≤r<ROWS và 0≤c<COLS. Mảng được dựng lại từ trạng thái rắn/mồi trước khi in để tránh ký tự cũ bị sót; đây là ảnh chụp hiển thị, không phải nguồn dữ liệu luật chơi.':'Trong code, x là chỉ số cột và y là chỉ số hàng; vì vậy board[y][x] là ô tương ứng. Tọa độ hợp lệ thỏa 0≤x<COLS và 0≤y<ROWS. Mảng char[ROWS][COLS] chỉ phục vụ dựng hình; danh sách rắn và tọa độ mồi mới là trạng thái luật chơi. [1]',
'Game Loop lặp việc nhận hướng, tính ô kế tiếp, kiểm tra va chạm, cập nhật rắn/điểm/mồi, hiển thị rồi chờ. Thread.sleep(delay) dừng luồng gọi trong khoảng mili giây, tạo tốc độ và hạn chế chiếm CPU. Thời gian đánh thức không chính xác tuyệt đối; phiên bản cơ bản dùng chu kỳ cố định, bản nâng cao có thể đo System.nanoTime() và bù sai lệch. InterruptedException cần khôi phục cờ ngắt rồi thoát có kiểm soát.':'Game Loop đọc các lệnh đang chờ, dựng và hiển thị trạng thái, ngủ theo khoảng nhịp hiện tại rồi cập nhật một bước. Khoảng nhịp ban đầu là 180 ms; cứ mỗi 50 điểm, cấp độ tăng một và khoảng nhịp giảm 20 ms, tối thiểu 70 ms. Thread.sleep không bảo đảm thời điểm thức dậy chính xác tuyệt đối; bản hiện tại chưa bù sai lệch bằng System.nanoTime(). Khi bị ngắt, chương trình khôi phục cờ ngắt và kết thúc ván. [4]',
'Java chuẩn đọc Console theo dòng nên luồng nhập riêng có thể dùng BufferedReader.readLine() để không chặn Game Loop. Khi chạy bằng run.bat, launcher PowerShell đọc phím tức thời bằng Console.KeyAvailable và Console.ReadKey(), ánh xạ WASD/phím mũi tên rồi gửi lệnh theo dòng vào Java. Người chơi không cần Enter; nếu chạy trực tiếp lớp Java, đầu vào chuẩn có thể trở lại cơ chế theo dòng.':'Trên Windows, run.bat gọi PowerShell; run.ps1 dùng Console.KeyAvailable và Console.ReadKey() để đọc từng phím WASD, phím mũi tên, Q, Y hoặc N mà không cần Enter. Lệnh được gửi theo dòng qua stdin cho luồng ConsoleInput dùng BufferedReader. Cách này yêu cầu chạy qua launcher và không áp dụng nguyên trạng khi chạy trực tiếp lớp Java. [6]',
'Trong sản phẩm, run.bat dùng Console.KeyAvailable và Console.ReadKey() của PowerShell để nhận cả WASD lẫn phím mũi tên mà không cần Enter hoặc thư viện ngoài. JNativeHook là một phương án khác nếu muốn bắt phím toàn cục từ Java, nhưng không được dùng trong bản này.':'Launcher chỉ bắt phím khi cửa sổ Console đang hoạt động; chương trình không cài hook bàn phím toàn cục và không dùng JNativeHook.',
'Ô kế tiếp bằng tọa độ đầu cộng vector hướng. Va tường nếu vượt biên; va thân nếu ô kế tiếp còn bị chiếm. Nếu không ăn, đuôi rời đi cùng nhịp nên đi vào ô đuôi cũ có thể hợp lệ; nếu ăn thì đuôi được giữ lại. Sinh mồi bằng cách thử tọa độ đến khi không thuộc rắn là đơn giản nhưng kém hiệu quả khi bàn gần đầy. Liệt kê ô trống rồi chọn ngẫu nhiên tốn O(RC) nhưng bảo đảm kết thúc; lưới đầy cần được xem là thắng hoặc trạng thái hoàn thành thay vì lặp vô hạn.':'Ô kế tiếp được tính từ đầu rắn cộng vector hướng. Va tường được kiểm tra theo biên; va thân duyệt các đốt, ngoại trừ ô đuôi nếu đuôi sẽ rời ở nhịp không ăn. spawnFood() đánh dấu các ô đang chiếm, liệt kê ô trống vào ArrayList rồi chọn một chỉ số ngẫu nhiên. Cách này tốn O(n+RC), kết thúc hữu hạn kể cả khi bàn đầy; hiện chương trình kết thúc với thông báo bàn đã kín nhưng chưa phân loại đây là trạng thái thắng. [3], [5]',
'Báo cáo liên kết yêu cầu với thiết kế, mã tham chiếu và ca kiểm thử. Kết quả được đánh giá dựa trên minh chứng chạy thực tế; tài liệu không đồng nhất mã nguồn với sản phẩm đã kiểm chứng.':'Các yêu cầu được liên kết với thiết kế, mã nguồn trong dự án và các ca kiểm thử. Bảng kiểm thử phân biệt lần chạy nhanh đã ghi nhận với các tình huống chưa được kiểm tra.',
'Game quản lý trạng thái/luật; luồng nhập nhận chuỗi và chỉ cập nhật hướng yêu cầu; render chuyển trạng thái thành ký tự. Dù chương trình có thể nằm trong một tệp, phương thức được tách theo trách nhiệm để dễ hiểu và có thể phân lớp về sau. Luồng trò chơi là nơi duy nhất sửa tọa độ, điểm và trạng thái nhằm tránh sửa đồng thời LinkedList hoặc mảng.':'Kiến trúc triển khai gồm sáu lớp Java riêng trong package vn.edu.epu.snake. ConsoleInput đọc lệnh ở luồng nền; SnakeGame điều phối vòng lặp; GameState sở hữu và cập nhật luật chơi; ConsoleRenderer dựng Console; ScoreBoard quản lý tệp điểm. Các phương thức liên quan trạng thái được đồng bộ và bàn chơi trả ra dưới dạng bản sao để renderer không sửa dữ liệu nội bộ.',
'Trong phụ lục, Direction và Game là lớp lồng để đơn giản hóa việc chạy một tệp; Point dùng java.awt.Point làm dữ liệu tọa độ, không tạo thành phần đồ họa.':'Sơ đồ lớp tương ứng với mã nguồn triển khai: Direction, GameState, ConsoleInput, ConsoleRenderer, ScoreBoard và SnakeGame. Tọa độ hiện dùng java.awt.Point; đây là phụ thuộc module java.desktop dù chương trình không sử dụng thành phần đồ họa.',
'Luồng nhập chỉ ghi hướng; luồng trò chơi sở hữu trạng thái còn lại. Biến volatile cung cấp khả năng quan sát giá trị mới giữa các luồng nhưng không biến các thao tác trên toàn bộ trạng thái thành giao dịch đa luồng.':'ConsoleInput chuyển lệnh tới SnakeGame; GameState nhận tối đa hai hướng đang chờ trong ArrayDeque và áp dụng chúng theo thứ tự ở các nhịp sau. Việc đọc lệnh dùng BlockingQueue; các phương thức thay đổi GameState được đồng bộ. Trạng thái không được chia sẻ để nhiều luồng cùng sửa danh sách rắn.',
'spawnFood chọn tọa độ ngẫu nhiên trong bàn và loại ô thuộc thân. Phiên bản tham chiếu nên xác định ô trống trước để tránh lặp vô hạn khi kín bàn; nếu không còn ô trống, food đặt null và trò chơi kết thúc như trạng thái hoàn tất.':'spawnFood() đánh dấu các ô đang có rắn trong mảng boolean, duyệt bàn và lưu các ô trống vào ArrayList<Point>, sau đó chọn một phần tử bằng random.nextInt(size). Mồi không xuất hiện trên rắn. Nếu không còn ô trống, food nhận null và GameState kết thúc ván; hiện chưa có kiểu kết quả WIN riêng.',
'Va tường, va thân, lệnh Q hoặc hoàn tất bàn làm cờ kết thúc bật. Game Loop dừng cập nhật, vẽ trạng thái cuối và in điểm. Khi Thread.sleep bị ngắt, khôi phục cờ ngắt trước khi kết thúc. Nếu cần thông báo khác nhau, lưu riêng nguyên nhân kết thúc bằng kiểu enum.':'Ván kết thúc khi va tường, va thân, người chơi nhấn Q hoặc bàn không còn ô trống. GameState lưu nguyên nhân bằng chuỗi endReason; SnakeGame vẽ trạng thái cuối, in lý do, điểm và bảng điểm. Trường hợp bàn kín hiện được xử lý an toàn nhưng chưa có enum phân biệt thắng với thua.',
'Launcher run.bat dùng cầu nối PowerShell để nhận WASD và phím mũi tên ngay khi nhấn, sau đó chuyển lệnh vào stdin của Java. Cách này tránh phụ thuộc thư viện hook toàn cục như JNativeHook. Khi chạy trực tiếp lớp Java, đầu vào Console chuẩn có thể yêu cầu Enter.':'run.bat thiết lập mã trang UTF-8 và gọi run.ps1. Launcher PowerShell đọc phím tức thời, ánh xạ WASD/phím mũi tên cùng Q/Y/N rồi chuyển lệnh vào stdin của Java; không dùng thư viện hook toàn cục. Chạy trực tiếp lớp Java không qua launcher không có cầu nối Console.ReadKey này.',
'Đầu vào dạng dòng cần nhấn Enter; ANSI không giống nhau ở mọi terminal; hướng lưu mới nhất có thể ghi đè lệnh nhập nhanh; sinh mồi thử ngẫu nhiên tốn hơn khi gần đầy nếu không kiểm tra trạng thái kín. Một tệp phù hợp bài tập nhỏ nhưng chưa tối ưu cho kiểm thử đơn vị và mở rộng.':'Kiểm tra va chạm và dựng thân dùng get(i) trên LinkedList nên có thể tốn O(n²); java.awt.Point kéo theo module java.desktop và là kiểu tọa độ mutable. Launcher phím tức thời chỉ dành cho Windows, hiệu ứng ANSI tùy terminal. Việc đọc bảng điểm bỏ qua lỗi I/O im lặng; trạng thái kết thúc dùng chuỗi, chưa phân biệt thắng/thua bằng enum. Chưa có constructor để cố định Random và trạng thái ban đầu cho kiểm thử đơn vị.',
'Bản tham chiếu có phạm vi nhỏ, tốc độ cố định và đầu vào theo dòng. Xóa màn hình phụ thuộc ANSI; cấu trúc một tệp gây khó khi mở rộng. Quan trọng hơn, kết quả vận hành chưa được xác minh trong tài liệu, nên cần chạy, sửa lỗi và ghi nhận minh chứng.':'Dự án có tốc độ/cấp độ, nhập tức thời qua launcher Windows, lưu điểm và chơi lại; tuy vậy, thuật toán duyệt LinkedList bằng chỉ số chưa tối ưu, dùng Point từ java.desktop, thông báo lỗi đọc điểm còn hạn chế và chưa có kiểm thử tự động. Hình chụp sản phẩm cùng minh chứng các ca kiểm thử cần được nhóm bổ sung.',
'Thay đầu vào dòng bằng bắt phím tức thời và hỗ trợ phím mũi tên.':'Tối ưu các vòng duyệt LinkedList bằng iterator/for-each để giữ chi phí kiểm tra và dựng rắn ở O(n); cân nhắc Cell bất biến để bỏ phụ thuộc java.desktop.',
'Tách Game, Renderer, InputHandler; viết kiểm thử đơn vị cho di chuyển và va chạm.':'Tiêm Random có seed và trạng thái ban đầu để kiểm thử xác định các ca di chuyển, va chạm và bàn gần đầy.',
'Điều chỉnh tốc độ/cấp độ; bổ sung tạm dừng và chọn kích thước bàn.':'Bổ sung enum EndReason để phân biệt va tường, tự va chạm, dừng chủ động và thắng khi bàn kín.',
'Lưu điểm cao cục bộ với kiểm soát lỗi đọc/ghi.':'Báo lỗi I/O cụ thể, lưu dữ liệu điểm an toàn hơn và kiểm thử khôi phục khi tệp sai định dạng.',
'Chọn mồi từ tập ô trống và định nghĩa thắng khi bàn kín.':'Dùng System.nanoTime() để bù sai lệch nhịp và giảm nhấp nháy bằng cách kết xuất mỗi khung thành một lần ghi.',
'Chạy kiểm thử trên terminal mục tiêu, lưu log/ảnh và cập nhật Bảng 5.1.':'Chạy đầy đủ TC01–TC12 trên terminal mục tiêu, lưu log/ảnh thật và cập nhật Bảng 3.2 cùng Bảng B.1.'}

for p in d.paragraphs:
    old=p.text.strip()
    if old in repl:
        p.text=repl[old]
        for r in p.runs:r.font.name='Times New Roman';r.font.color.rgb=BLACK
    if old.startswith('Bước 6.') and 'Bảng 5.1' in old:p.text=old.replace('Bảng 5.1','Bảng 3.2 và Bảng B.1')
    if old=='Launcher chỉ bắt phím khi cửa sổ Console đang hoạt động; chương trình không cài hook bàn phím toàn cục và không dùng JNativeHook.':p.text=''
    if re.match(r'^1\.8\.[1-6]\.',old) or old in ('3.16.1. Các trường hợp kiểm thử','3.16.2. Kết quả kiểm thử từng chức năng'):p.style='Heading 3'
    if old in ('1. Kết quả đạt được','2. Những kiến thức và kỹ năng tích lũy','3. Những hạn chế còn tồn tại','4. Hướng phát triển trong tương lai'):
        p.text=old[3:]

# Insert source-based citations and access dates.
for p in d.paragraphs:
    t=p.text.strip()
    if t.startswith('[9] Oracle. Point,'):
        p.text=t+' (truy cập ngày 07/12/2026).'
    elif re.match(r'^\[\d+\] Oracle\.',t) and 'truy cập ngày' not in t:
        p.text=t+' (truy cập ngày 07/12/2026).'
    elif t.startswith('Truy cập ngày 02/11/2026;'):
        p.text='Ngày truy cập từng nguồn được ghi trong từng mục tài liệu tham khảo.'

# Replace obsolete one-file appendix by the project's exact source files.
ps=list(d.paragraphs)
A=next(p for p in ps if p.text.strip().startswith('PHỤ LỤC A.'))
B=next(p for p in ps if p.text.strip().startswith('PHỤ LỤC B.'))
ia,ib=ps.index(A),ps.index(B)
for p in ps[ia+1:ib]:p._p.getparent().remove(p._p)
A.text='PHỤ LỤC A. MÃ NGUỒN SẢN PHẨM'
for r in A.runs:r.font.name='Times New Roman';r.font.color.rgb=BLACK
def before(anchor,text,size=8.5,bold=False):
    el=OxmlElement('w:p');anchor._p.addprevious(el);p=Paragraph(el,anchor._parent)
    p.style='Normal';p.paragraph_format.space_before=Pt(0);p.paragraph_format.space_after=Pt(0);p.paragraph_format.line_spacing=1.0
    r=p.add_run(text);r.font.name='Times New Roman';r.font.size=Pt(size);r.font.color.rgb=BLACK;r.bold=bold
    return p
before(B,'Danh sách được trích trực tiếp từ dự án snake-console-java khi cập nhật báo cáo. Hai launcher Windows cũng được đưa vào vì chúng chịu trách nhiệm nhận phím tức thời.',10)
files=['src/main/java/vn/edu/epu/snake/Direction.java','src/main/java/vn/edu/epu/snake/GameState.java','src/main/java/vn/edu/epu/snake/ConsoleInput.java','src/main/java/vn/edu/epu/snake/ConsoleRenderer.java','src/main/java/vn/edu/epu/snake/ScoreBoard.java','src/main/java/vn/edu/epu/snake/SnakeGame.java','run.bat','run.ps1']
for rel in files:
    before(B,rel,10,True)
    before(B,(ROOT/rel).read_text(encoding='utf-8').rstrip(),8.25)
for p in d.paragraphs:
    if p.text.strip().startswith('Phụ lục này cung cấp danh sách kiểm tra'):
        p.text='Phụ lục này ghi các bất biến dữ liệu và cách tiến hành kiểm thử. Chỉ kết quả có quan sát được ghi nhận; trường hợp thiếu ảnh hoặc log được nêu rõ.'

d.save(DOC)
print('Updated report claims and replaced stale appendix with',len(files),'project files.')

