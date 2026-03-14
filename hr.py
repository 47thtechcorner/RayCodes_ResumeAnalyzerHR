import os
import ollama
from docx import Document
from PyPDF2 import PdfReader

def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            text += page.extract_text() or ""
    except Exception as e:
        print(f"Error reading PDF {pdf_path}: {e}")
    return text

def extract_text_from_docx(docx_path):
    text = ""
    try:
        doc = Document(docx_path)
        for para in doc.paragraphs:
            text += para.text + "\n"
    except Exception as e:
        print(f"Error reading DOCX {docx_path}: {e}")
    return text

def extract_text_from_txt(txt_path):
    try:
        with open(txt_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading TXT {txt_path}: {e}")
    return ""

def summarize_resume(file_path):
    print(f"[*] Processing: {os.path.basename(file_path)}...")
    
    ext = os.path.splitext(file_path)[1].lower()
    if ext == '.pdf':
        content = extract_text_from_pdf(file_path)
    elif ext == '.docx':
        content = extract_text_from_docx(file_path)
    elif ext == '.txt':
        content = extract_text_from_txt(file_path)
    else:
        print(f"[!] Unsupported file type: {ext}")
        return

    if not content.strip():
        print("[!] No content extracted.")
        return

    prompt = f"""
    You are an expert HR assistant. Summarize the following messy resume data.
    Focus on extracting:
    1. Full Name
    2. Core Skills (list them clearly)
    3. Total Years of Experience (calculated from the dates provided)
    4. Key Work History (last 2-3 roles)
    
    Provide a clean, professional summary.
    
    RESUME DATA:
    {content}
    """

    try:
        # Using llama3.2:1b as it's more reliable on this system
        response = ollama.generate(model='llama3.2:1b', prompt=prompt)
        print("\n" + "="*50)
        print(f"CANDIDATE SUMMARY: {os.path.basename(file_path)}")
        print("="*50)
        print(response['response'].strip())
        print("="*50 + "\n")
    except Exception as e:
        print(f"[!] Error generated during LLM processing: {e}")

def main():
    # Scan current directory for resumes
    files = [f for f in os.listdir('.') if f.endswith(('.txt', '.pdf', '.docx')) and f != 'requirements.txt']
    
    if not files:
        print("[!] No resumes found in the current directory.")
        return

    for file in files:
        summarize_resume(file)

if __name__ == "__main__":
    main()
