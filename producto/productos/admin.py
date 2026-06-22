from django.contrib import admin

from .models import Producto, Categoria


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = (
        'nombre',
        'categoria',
        'marca',
        'precio',
        'activo',
        'destacado',
        'stock',
    )
    list_filter = ('activo', 'destacado', 'categoria', 'marca')
    search_fields = ('nombre', 'descripcion', 'marca')


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')
    search_fields = ('nombre', 'descripcion')
