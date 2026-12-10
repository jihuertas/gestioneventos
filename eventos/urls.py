from django.urls import path
from .views import *

urlpatterns = [
    path('', listaeventos, name='listaeventos' ),
    path('eventos/nuevo', nuevoevento, name='nuevoevento' ),
    path('eventos/detalle/<int:pk>', detalleevento, name='detalleevento' ),
    path('eventos/editar/<int:pk>', editarevento, name='editarevento' ),
    path('eventos/eliminar/<int:pk>', eliminarevento, name='eliminarevento' ),
    path('contacto', contacto, name='contacto' ),
]
