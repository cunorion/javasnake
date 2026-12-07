from docx import Document
from pathlib import Path
p=Path(r'C:\Users\ADMIN\Downloads\BAO_CAO_CHUYEN_DE_LAP_TRINH_JAVA_SNAKE.docx')
d=Document(p)
t=next(t for t in d.tables if len(t.columns)==3 and any('Ca sử dụng' in c.text for c in t.rows[0].cells))
print('exists=',p.exists(),'bytes=',p.stat().st_size,'rows=',len(t.rows),'ids=',[r.cells[0].text.replace('\n',' ')[:12] for r in t.rows[1:]])
print('embedded_images=',sum(len(x._p.xpath('.//w:drawing')) for x in d.paragraphs))

