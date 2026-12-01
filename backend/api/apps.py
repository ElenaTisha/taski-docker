"""Модуль приложения API."""

from django.apps import AppConfig


class ApiConfig(AppConfig):
    """Сериализатор модели Task."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'api'
