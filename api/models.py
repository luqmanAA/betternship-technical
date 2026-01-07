from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    is_borrowed = models.BooleanField(default=False)
    borrowed_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='borrowed_books',
        null=True, blank=True
    )

    def __str__(self):
        return self.title

