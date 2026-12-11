from django.contrib import admin

from .models import Metal, Piedra  # Importamos ambos modelos de esta app


@admin.register(Piedra)
class PiedraAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'activa')      # Columnas visibles en la lista
    list_filter = ('tipo', 'activa')                 # Filtros laterales
    search_fields = ('nombre', 'descripcion')        # Caja de búsqueda