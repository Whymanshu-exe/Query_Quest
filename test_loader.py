from backend.document_loader import load_pdf

file_path = "data/abap.pdf"

documents= load_pdf(file_path)

print("Total pages:",len(documents))

for doc in documents:
    print("\n Page:",doc.metadata["page"])
    print(doc.page_content[:500])
