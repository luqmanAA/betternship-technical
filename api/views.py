from django.shortcuts import render
from rest_framework import status
from rest_framework.generics import CreateAPIView
from rest_framework.response import Response

from api.models import Book
from api.serializers import BookSerializer, BorrowBookSerializer


# Create your views here.


class AddBookView(CreateAPIView):
    model = Book
    serializer_class = BookSerializer


class BorrowBookView(CreateAPIView):
    model = Book
    serializer_class = BorrowBookSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message": "Book borrowed successfully"},
            status=status.HTTP_201_CREATED
        )