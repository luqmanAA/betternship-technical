from django.contrib.auth.models import User
from rest_framework import serializers


class UserSerializer(serializers.ModelSerializer):
    name = serializers.CharField(max_length=255, source='username')

    class Meta:
        model = User
        fields = ['id', 'name']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
        )
        return user