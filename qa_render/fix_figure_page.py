from docx import Document
import re
p=r'C:\Users\ADMIN\Downloads\Java_BAO_CAO_USECASE_CAP_NHAT.docx'; d=Document(p)
for para in d.paragraphs:
    if para.text.strip().startswith('Hình 2.2. Sơ đồ lớp đề xuất\t'):
        for run in para.runs:
            if '\t' in run.text: run.text=re.sub(r'\t\d+$','\t25',run.text)
        break
else: raise SystemExit('Figure-list row Hình 2.2 not found')
d.save(p);print('Corrected Hình 2.2 page reference to 25.')
