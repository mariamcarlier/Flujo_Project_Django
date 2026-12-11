from django.contrib import admin

from .models import Metal, Piedra


@admin.register(Piedra)
class PiedraAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'activa')
    list_filter = ('tipo', 'activa')
    search_fields = ('nombre', 'descripcion')


@admin.register(Metal)
class MetalAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'activo')
    list_filter = ('tipo', 'activo')
    search_fields = ('nombre', 'descripcion')
