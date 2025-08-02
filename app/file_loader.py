import fitz  # PyMuPDF
import docx2txt

def load_file_text(file):
    ext = file.name.split(".")[-1].lower()
    if ext == "pdf":
        doc = fitz.open(stream=file.read(), filetype="pdf")
        return "\n".join([page.get_text() for page in doc])
    elif ext == "docx":
        return docx2txt.process(file)
    elif ext == "txt":
        return file.read().decode("utf-8")
    else:
        raise ValueError("Unsupported file type")