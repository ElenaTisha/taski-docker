"""Модуль приложения API."""

from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """Сериализатор модели Task."""

    class Meta:
        """Мета-параметры сериализатора."""

        model = Task
        fields = ('id', 'title', 'description', 'completed')
