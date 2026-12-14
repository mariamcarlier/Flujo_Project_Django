from django.urls import path

from . import views

app_name = 'transacciones'

urlpatterns = [
    path('', views.lista, name='lista'),
    path('nueva/', views.joya_crear, name='joya_crear'),
    path('<int:pk>/', views.joya_detalle, name='joya_detalle'),
    path('<int:pk>/editar/', views.joya_editar, name='joya_editar'),
    path('<int:pk>/eliminar/', views.joya_eliminar, name='joya_eliminar'),
]