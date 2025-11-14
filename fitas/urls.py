# fitas/urls.py
from django.urls import path
from fitas.views.base import Base

urlpatterns = [
    path('', Base, name='base'),
]