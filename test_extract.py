from docx import Document

import zipfile
import os

def test_extract(filepath):
    doc = Document(filepath)
    with open('test_output.txt', 'w', encoding='utf-8') as f:
        f.write("--- PARAGRAPHS ---\n")
        for p in doc.paragraphs:
            if p.text.strip():
                f.write(p.text + "\n")
                
        f.write("\n--- TABLES ---\n")
        for t in doc.tables:
            for row in t.rows:
                f.write(" | ".join([cell.text.strip() for cell in row.cells]) + "\n")
                
    print("Extracting media files...")
    with zipfile.ZipFile(filepath, 'r') as zip_ref:
        media_files = [n for n in zip_ref.namelist() if n.startswith('word/media/')]
        print(f"Found {len(media_files)} images: {media_files}")

test_extract("restuarants/Itminaan Matka Biryani.docx")
