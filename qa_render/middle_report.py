from docx import Document
D=Document(r'C:\Users\ADMIN\Downloads\BAO_CAO_CHUYEN_DE_LAP_TRINH_JAVA_SNAKE.docx')
for i in list(range(108,220))+list(range(217,229)):
 if i<len(D.paragraphs) and D.paragraphs[i].text.strip(): print(f'P{i:04d} [{D.paragraphs[i].style.name}] {D.paragraphs[i].text.strip()}')
