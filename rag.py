from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from .models import Book
model = SentenceTransformer('all-MiniLM-L6-v2')

index = None
book_data = []
def build_index():
    global index, book_data

    books = Book.objects.all()
    book_data = list(books)

    texts = [
        f"{b.title} {b.author} {b.description}"
        for b in books
    ]

    embeddings = model.encode(texts)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings).astype('float32'))

    print("✅ FAISS Index Built Successfully")
def search_books(query):
    global index, book_data

    if index is None:
        build_index()

    query_vec = model.encode([query])

    D, I = index.search(np.array(query_vec).astype('float32'), k=3)

    results = []

    for i in I[0]:
        try:
            i = int(i)   

            if i < len(book_data):
                b = book_data[i]

                results.append({
                    "title": b.title,
                    "author": b.author,
                    "description": b.description
                })

        except:
            continue

    return results