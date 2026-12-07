from docx import Document
from docx.shared import RGBColor
p=r'C:\Users\ADMIN\Downloads\Java_BAO_CAO_USECASE_CAP_NHAT.docx'; d=Document(p)
black=RGBColor(0,0,0)
for style in d.styles:
    try:
        style.font.name='Times New Roman'
        style.font.color.rgb=black
    except Exception:
        pass

def normalize_paragraph(paragraph):
    for run in paragraph.runs:
        if run.text:
            run.font.name='Times New Roman'
            run.font.color.rgb=black
for para in d.paragraphs: normalize_paragraph(para)
for table in d.tables:
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs: normalize_paragraph(para)
for section in d.sections:
    for part in (section.header, section.footer, section.first_page_header, section.first_page_footer, section.even_page_header, section.even_page_footer):
        for para in part.paragraphs: normalize_paragraph(para)
        for table in part.tables:
            for row in table.rows:
                for cell in row.cells:
                    for para in cell.paragraphs: normalize_paragraph(para)
d.save(p)
print('Set report text and styles to Times New Roman and black while preserving existing font sizes.')
