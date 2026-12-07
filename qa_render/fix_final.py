from docx import Document
from docx.shared import RGBColor
from pathlib import Path
p=Path(r'C:\Users\ADMIN\Downloads\Java_BAO_CAO_USECASE_CAP_NHAT.docx')
d=Document(p)
pars=d.paragraphs
img=next(x for x in pars if x._p.xpath('.//w:drawing') and x.text.strip()=='S')
cap=next(x for x in pars if x.text.strip().startswith('Hình 2.4. Sơ đồ thuật toán một nhịp trò chơi'))
# Remove the stray visible letter embedded beside the drawing.
for r in list(img.runs):
    if r.text.strip()=='S':
        r._element.getparent().remove(r._element)
# Keep the caption paired with its diagram.
cap._p.getparent().remove(cap._p)
img._p.addnext(cap._p)
# All caption lettering remains black, including the newly added product-photo placeholder caption.
for para in d.paragraphs:
    if para.text.strip().startswith('Hình 3.2. Ảnh chụp sản phẩm'):
        for run in para.runs:
            if run.text:
                run.font.color.rgb=RGBColor(0,0,0)
d.save(p)
print('Updated image caption order, removed stray diagram letter, set screenshot caption to black.')
