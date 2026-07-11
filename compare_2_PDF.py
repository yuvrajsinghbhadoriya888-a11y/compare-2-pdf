import hashlib
pdf1 = "first-pdf.pdf"
pdf2 = "second-pdf.pdf"

def generate_hash(file_path):
    hash_object = hashlib.sha256()

    with open(file_path, "rb") as file:
      for chunk in iter(lambda: file.read(4096), b""):
       hash_object.update(chunk)

    return hash_object.hexdigest()
hash1 = generate_hash(pdf1)
hash2 = generate_hash(pdf2)

if hash1 == hash2:
    print("The PDF files are identical.")
else:
    print("The PDF files are different.")