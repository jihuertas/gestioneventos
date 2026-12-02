from django.urls import path
from .views import *

urlpatterns = [
    path('', listaeventos, name='listaeventos' ),
    path('evento/nuevo', nuevoevento, name='nuevoevento' ),
]
