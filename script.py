import os
from PyPDF2 import PdfReader

INPUT_FOLDER = 'input'
OUTPUT_FOLDER = 'output'

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

for filename in os.listdir(INPUT_FOLDER):
    if filename.lower().endswith('.pdf'):
        pdf_path = os.path.join(INPUT_FOLDER, filename)
        reader = PdfReader(pdf_path)
        text = ''
        for page in reader.pages:
            text += page.extract_text() or ''
        md_filename = os.path.splitext(filename)[0] + '.md'
        md_path = os.path.join(OUTPUT_FOLDER, md_filename)
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(text)
print(f"Converted all PDFs in '{INPUT_FOLDER}' to markdown files in '{OUTPUT_FOLDER}' folder.")
