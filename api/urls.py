from django.urls import path

from api.views import AddBookView, BorrowBookView

urlpatterns = [
    path('books', AddBookView.as_view(), name='add-book'),
    path('borrow', BorrowBookView.as_view(), name='borrow-book'),

]