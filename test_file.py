from rag import chunk_text
from pdf_loader import extract_text_from_pdf

text = extract_text_from_pdf("sample.pdf")
chunks = chunk_text(text)

print("Total chunks:", len(chunks))
print("\nFirst chunk:\n")
print(chunks[0])