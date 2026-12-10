from django.urls import path
from .views import *

urlpatterns = [
    path('', listaeventos, name='listaeventos' ),
    path('eventos/nuevo', nuevoevento, name='nuevoevento' ),
    path('eventos/editar/<int:pk>', editarevento, name='editarevento' ),
    path('contacto', contacto, name='contacto' ),
]
