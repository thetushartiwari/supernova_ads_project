import os
from docx import Document

DOCX_DIR = "data/raw_scripts"
TXT_OUTPUT_DIR = "data/raw_scripts_txt"

os.makedirs(TXT_OUTPUT_DIR, exist_ok=True)

def convert_docx_to_txt():
    for file in os.listdir(DOCX_DIR):
        if not file.lower().endswith(".docx"):
            continue

        docx_path = os.path.join(DOCX_DIR, file)
        txt_path = os.path.join(TXT_OUTPUT_DIR, file.replace(".docx", ".txt"))

        document = Document(docx_path)

        lines = []
        for para in document.paragraphs:
            text = para.text.strip()
            if text:
                lines.append(text)

        full_text = "\n".join(lines)

        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(full_text)

        print(f"Converted → {txt_path}")

if __name__ == "__main__":
    convert_docx_to_txt()
