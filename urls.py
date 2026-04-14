from django.urls import path
from .views import books_api, book_summary, delete_book, recommend_books, ask_ai

urlpatterns = [
    path('', books_api),
    path('summary/', book_summary),
    path('delete/<int:pk>/', delete_book),
    path('recommend/<int:pk>/', recommend_books),

    # 🧠 AI RAG ENDPOINT
    path('ask-ai/', ask_ai),
]