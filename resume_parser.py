import PyPDF2
from docx import Document

def extract_text(filepath):
    text = ''
    if filepath.endswith('.pdf'):
        with open(filepath, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text()
    elif filepath.endswith('.docx'):
        doc = Document(filepath)
        for p in doc.paragraphs:
            text += p.text + ' '
    return text.lower()
