import hashlib
pdf1 = "first-pdf.pdf"
pdf2 = "second-pdf.pdf"

def generate_hash(file_path):
    hash_object = hashlib.sha256()