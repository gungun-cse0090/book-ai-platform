from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer
from .rag import search_books

@api_view(['GET', 'POST'])
def books_api(request):

    if request.method == 'GET':
        books = Book.objects.all()
        search = request.GET.get('search')
        if search:
            books = books.filter(title__icontains=search)
        rating = request.GET.get('rating')
        if rating:
            books = books.filter(rating=rating)

        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.data)
@api_view(['GET'])
def book_summary(request):

    books = Book.objects.all()

    data = []
    for book in books:
        data.append({
            "title": book.title,
            "summary": f"{book.title} by {book.author} is about {book.description}"
        })

    return Response(data)
@api_view(['DELETE'])
def delete_book(request, pk):

    try:
        book = Book.objects.get(id=pk)
        book.delete()
        return Response({"message": "Book deleted successfully"})
    except Book.DoesNotExist:
        return Response({"error": "Book not found"})
@api_view(['GET'])
def recommend_books(request, pk):

    try:
        book = Book.objects.get(id=pk)

        recommendations = Book.objects.filter(
            rating=book.rating
        ).exclude(id=pk)[:3]

        serializer = BookSerializer(recommendations, many=True)

        return Response({
            "your_book": book.title,
            "recommendations": serializer.data
        })

    except Book.DoesNotExist:
        return Response({"error": "Book not found"})


@api_view(['GET'])
def ask_ai(request):

    question = request.GET.get('q')

    if not question:
        return Response({
            "error": "Please provide ?q=your question"
        })

    results = search_books(question)

    if not results:
        return Response({"answer": "No relevant books found"})

    best = results[0]

    return Response({
        "question": question,
        "answer": f"{best['title']} by {best['author']} is relevant. {best['description']}",
        "sources": results
    })