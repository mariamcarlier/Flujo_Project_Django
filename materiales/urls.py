from django.urls import path

from . import views

app_name = 'materiales'

urlpatterns = [
    path('', views.lista, name='lista'),
    path('piedras/nueva/', views.piedra_crear, name='piedra_crear'),
    path('piedras/<int:pk>/', views.piedra_detalle, name='piedra_detalle'),
    path('piedras/<int:pk>/editar/', views.piedra_editar, name='piedra_editar'),
    path('piedras/<int:pk>/eliminar/', views.piedra_eliminar, name='piedra_eliminar'),
    path('metales/nuevo/', views.metal_crear, name='metal_crear'),
    path('metales/<int:pk>/', views.metal_detalle, name='metal_detalle'),
    path('metales/<int:pk>/editar/', views.metal_editar, name='metal_editar'),
    path('metales/<int:pk>/eliminar/', views.metal_eliminar, name='metal_eliminar'),
]
