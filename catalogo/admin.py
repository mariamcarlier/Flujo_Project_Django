from django.contrib import admin

from .models import Coleccion, Producto


@admin.register(Coleccion)
class ColeccionAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'temporada', 'activa')
    list_filter = ('activa', 'temporada')
    search_fields = ('nombre', 'temporada')


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'coleccion', 'precio', 'activo')
    list_filter = ('activo', 'coleccion')
    search_fields = ('nombre', 'descripcion', 'coleccion__nombre')
    list_select_related = ('coleccion',)
