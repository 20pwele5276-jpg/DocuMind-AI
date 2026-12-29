from document_processor import process_document
from rag_pipeline import create_vector_database, answer_question


print("\nDOCUMIND AI - COMPLETE RAG TEST")
print("================================")

# 1. Process document
print("\nProcessing document...")

chunks = process_document("data/sample.txt")

print("Document processed successfully!")

# 2. Create vector database
print("\nCreating vector database...")

vector_database = create_vector_database(chunks)

print("Vector database ready!")

# 3. Ask question
question = "What is Deep Learning?"

print("\nQuestion:", question)

# 4. Generate answer
print("\nGenerating answer...")

result = answer_question(question, vector_database)

# 5. Display answer
print("\nDOCUMIND AI ANSWER")
print("==================")

print(result["answer"])

# 6. Display sources
print("\nSOURCES")
print("=======")

for source in result["sources"]:
    print(source)

print("\nSUCCESS: Complete RAG pipeline working!")