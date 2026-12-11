from django.contrib import admin

from .models import JoyasPerdidas


@admin.register(JoyasPerdidas)
class PerdidasAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'estado', 'causas')
    list_filter = ('sede', 'fecha')
    search_fields = ('nombre', 'encargado')

