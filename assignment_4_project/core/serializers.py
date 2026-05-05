# STUDENT TODO: Create authentication serializers
from rest_framework import serializers
from djoser.serializers import UserCreateSerializer
from django.contrib.auth import get_user_model
from project_management.models import Project, Task

User = get_user_model()

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'

class CustomUserCreateSerializer(UserCreateSerializer):
    class Meta(UserCreateSerializer.Meta):
        model = User
        fields = ('id', 'username', 'password', 'role')

    def create(self, validated_data):
        role = validated_data.pop('role', '')
        user = User.objects.create_user(**validated_data)
        user.role = role
        user.save()
        return user