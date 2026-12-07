from docx import Document
p=r'C:\Users\ADMIN\Downloads\BAO_CAO_CHUYEN_DE_LAP_TRINH_JAVA_SNAKE.docx'
d=Document(p)
for i,x in enumerate(d.paragraphs):
 t=x.text.strip()
 if t: print(f'P{i:04d} [{x.style.name}] {t}')
for ti,t in enumerate(d.tables):
 print(f'\nTABLE {ti} {len(t.rows)}x{len(t.columns)}')
 for row in t.rows:
  print(' || '.join(c.text.replace('\n',' / ') for c in row.cells))
