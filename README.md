# Compare2PDFs

## 📌 Overview

Compare2PDFs is a beginner-friendly Python project that checks whether two PDF files are identical by generating and comparing their SHA-256 hash values using Python's built-in `hashlib` module.

Instead of comparing the PDFs word by word, the program compares their cryptographic hashes. If both hashes are the same, the PDF files are identical. Otherwise, they are different.

## 🚀 Features

* Compare two PDF files quickly.
* Uses the SHA-256 hashing algorithm.
* Reads PDF files in chunks for better memory efficiency.
* Simple and easy-to-understand Python code.
* Beginner-friendly project structure.

## 🛠️ Technologies Used

* Python 3
* hashlib (built-in Python module)

## 📂 Project Structure

```
Compare2PDFs/
│── compare_2_PDF.py
│── first-pdf.pdf
│── second-pdf.pdf
└── README.md
```

## ▶️ How to Run

1. Clone the repository.
2. Place the two PDF files in the project folder.
3. Update the filenames in `compare_2_PDF.py` if needed.
4. Run the program:

```bash
python compare_2_PDF.py
```

## 📖 How It Works

1. Opens both PDF files in binary mode.
2. Reads each file in small chunks.
3. Generates a SHA-256 hash for each PDF.
4. Compares the generated hashes.
5. Displays whether the PDFs are identical or different.

## 📚 Concepts Learned

* Python file handling
* Binary file reading (`rb`)
* Functions and return values
* SHA-256 hashing
* Reading files in chunks
* Loops and conditional statements
* Comparing file integrity using hash values
* Git and GitHub version control

## ⚠️ Note

This project checks whether two PDF files are **byte-for-byte identical**. It does **not** compare the visible text or identify which words or pages are different.

