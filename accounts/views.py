from django.contrib.auth.models import User
from rest_framework.generics import CreateAPIView, RetrieveAPIView
from rest_framework.response import Response

from accounts.serializers import UserSerializer
from api.serializers import BookSerializer


# Create your views here.

class AddUserView(CreateAPIView):
    model = User
    serializer_class = UserSerializer


class UserBooksView(RetrieveAPIView):
    model = User
    queryset = User.objects.all()

    def get(self, request, *args, **kwargs):
        user = self.get_object()
        borrowed_books = user.borrowed_books.all()
        data = BookSerializer(borrowed_books, many=True).data
        return Response(
            data,
            status=200
        )