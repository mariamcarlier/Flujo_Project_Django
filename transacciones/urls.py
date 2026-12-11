from django.urls import path

from . import views

app_name = 'transacciones'

urlpatterns = [
    path('', views.lista, name='lista'),
    
    path('transacciones/nueva/', views.joya_crear, name='joya_crear'),
    
    path('transacciones/<int:pk>/', views.joya_detalle, name='joya_detalle'),
    
    path('transacciones/<int:pk>/editar/', views.joya_editar, name='joya_editar'),
    
    path('transacciones/<int:pk>/eliminar/', views.joya_eliminar, name='joya_eliminar'),

]
