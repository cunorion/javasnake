from docx import Document
from docx.shared import RGBColor
from pathlib import Path
p=Path(r'C:\Users\ADMIN\Downloads\Java_BAO_CAO_USECASE_CAP_NHAT.docx')
d=Document(p); paras=d.paragraphs
# Restore the lost figure-list row after Hình 2.3 and correct its page.
wrong=next(x for i,x in enumerate(paras) if i>200 and x.text.strip().startswith('Hình 2.4. Sơ đồ thuật toán một nhịp trò chơi\t'))
wrong.text='Hình 2.4. Sơ đồ thuật toán một nhịp trò chơi\t28'
list23=next(x for i,x in enumerate(paras) if i<150 and x.text.strip().startswith('Hình 2.3. Sơ đồ phân rã chức năng chương trình'))
wrong._p.getparent().remove(wrong._p); list23._p.addnext(wrong._p)
# Pair the genuine centered caption with the diagram after the explanatory text in 2.9.
paras=d.paragraphs
img=next(paras[i] for i in range(200,len(paras)) if paras[i]._p.xpath('.//w:drawing') and i>0 and paras[i-1].text.strip().startswith('Bước lặp tiếp tục'))
actual=next(x for i,x in enumerate(paras) if i>200 and x.text.strip()=='Hình 2.4. Sơ đồ thuật toán một nhịp trò chơi')
actual._p.getparent().remove(actual._p); img._p.addnext(actual._p)
actual.alignment=1; actual.paragraph_format.keep_with_next=False
for r in actual.runs: r.font.color.rgb=RGBColor(0,0,0)
for run in list(img.runs):
    if run.text.strip()=='S': run._element.getparent().remove(run._element)
d.save(p)
print('Restored figure-list row; paired the actual caption with the diagram; corrected the page reference.')
