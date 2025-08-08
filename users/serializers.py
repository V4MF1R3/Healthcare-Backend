from rest_framework import serializers
from django.contrib.auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    name = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password', 'name')

    def create(self, validated_data):
        username = validated_data.get('username') or validated_data['email']
        email = validated_data['email']
        password = validated_data['password']
        name = validated_data['name']
        user = User.objects.create_user(username=username, email=email, password=password, first_name=name)
        return user
