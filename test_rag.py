
from document_processor import process_document
from rag_pipeline import create_vector_database, search_documents


def main():

    print("\nDOCUMIND AI - RAG TEST")
    print("======================")

    # Step 1: Process document
    print("\n1. Processing document...")

    chunks = process_document("data/sample.txt")

    print("Document processed!")
    print("Total chunks:", len(chunks))

    # Step 2: Create vector database
    print("\n2. Creating vector database...")

    vector_database = create_vector_database(chunks)

    print("Vector database created!")

    # Step 3: Ask a question
    question = "What is Deep Learning?"

    print("\n3. User question:", question)

    # Step 4: Retrieve relevant information
    print("\n4. Searching relevant information...")

    results = search_documents(
        question,
        vector_database,
        k=5
    )

    # Step 5: Display results
    print("\n5. RETRIEVED RESULTS")
    print("====================")

    for index, (document, score) in enumerate(results, start=1):

        print(f"\nResult {index}")
        print("Text:", document.page_content)
        print("Source:", document.metadata)
        print("Distance:", score)

    print("\nSUCCESS: RAG retrieval test completed!")


if __name__ == "__main__":
    main()
