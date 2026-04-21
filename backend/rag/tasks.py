import time
from .models import Document, DocumentChunk
# from sentence_transformers import SentenceTransformer

# Load model locally (lazy init inside task to prevent worker memory bloat, or initialize globally in prod)
# model = SentenceTransformer('all-MiniLM-L6-v2')

def process_document(document_id):
    try:
        doc = Document.objects.get(id=document_id)
        doc.status = 'processing'
        doc.save()

        # Simulate text extraction (We will implement PyPDF later)
        time.sleep(2)  # Mocking extraction delay
        extracted_text = "This is a synthesized mock text of a PDF for document " + doc.title
        
        # Simulate chunking
        chunks = [extracted_text[i:i+100] for i in range(0, len(extracted_text), 100)]
        
        # Simulate embedding generation using sentence-transformers
        # For now, we mock the embedding vector (384 dimensions)
        # embeddings = model.encode(chunks)
        
        for i, chunk_text in enumerate(chunks):
            # mock vector
            mock_embedding = [0.1] * 384
            DocumentChunk.objects.create(
                document=doc,
                content=chunk_text,
                page_number=1,
                embedding=mock_embedding
            )

        doc.status = 'completed'
        doc.save()
    except Exception as e:
        doc.status = 'failed'
        doc.save()
        raise e
