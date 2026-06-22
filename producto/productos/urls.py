from django.urls import path
from .views import (
    producto_list,
    producto_create,
    producto_detail,
    producto_delete,
)

app_name = 'productos'

urlpatterns = [
    path('producto/', producto_list, name='listar_Producto'),
    path('producto/crear/', producto_create, name='crear_Producto'),
    path('producto/actualizar/<int:pk>/', producto_detail, name='actualizar_Producto'),
    path('producto/eliminar/<int:pk>/', producto_delete, name='eliminar_Producto'),
]