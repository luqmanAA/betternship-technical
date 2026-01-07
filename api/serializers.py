from django.contrib.auth.models import User
from rest_framework import serializers

from api.models import Book


class BookSerializer(serializers.ModelSerializer):
    borrowed_by = serializers.ReadOnlyField(source='borrowed_by.username')

    class Meta:
        model = Book
        fields = (
            'id',
            'title',
            'author',
            'is_borrowed',
            'borrowed_by'
        )

        read_only_fields = ['is_borrowed', 'borrowed_by']


class BorrowBookSerializer(serializers.ModelSerializer):
    userId = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
    )
    bookId = serializers.PrimaryKeyRelatedField(
        queryset=Book.objects.all(),
    )

    class Meta:
        model = Book
        fields = (
            'bookId',
            'userId'
        )

    def validate(self, attrs):
        book = attrs.get('bookId')
        if book.is_borrowed:
            raise serializers.ValidationError({
                "bookId": "This book is already borrowed."
            })

        return attrs

    def create(self, validated_data):
        book = validated_data.get('bookId')
        user = validated_data.get('userId')
        book.is_borrowed = True
        book.borrowed_by = user
        book.save()
        return book

