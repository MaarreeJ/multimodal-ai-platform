from modules.rag_pipeline import RAGPipeline

rag = RAGPipeline()

# STEP 1
rag.ingest_pdf("uploads/sample.pdf")

# STEP 2
response = rag.query(
    "What is this document about?"
)

print("\n")
print(response)
