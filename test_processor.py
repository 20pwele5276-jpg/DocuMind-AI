
from document_processor import process_document

file_path = "data/sample.txt"

chunks = process_document(file_path)

print("\nDOCUMENT PROCESSING TEST")
print("------------------------")

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk["text"])
    print("Metadata:", chunk["metadata"])

print("\nSUCCESS: Document processed!")
