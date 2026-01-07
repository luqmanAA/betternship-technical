from django.urls import path

from accounts.views import AddUserView, UserBooksView

urlpatterns = [
    path('', AddUserView.as_view(), name='add_user'),
    path('/<int:pk>/borrowed', UserBooksView.as_view(), name='borrowed_books'),
]