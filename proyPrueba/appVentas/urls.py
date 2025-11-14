from django.urls import path
from . import views

urlpatterns = [
     path('', views.pagina_principal, name='pagina_principal'),
    path('admin/', views.listar_clientes, name='inicio'),
    
    # CLIENTES
    path('clientes/', views.listar_clientes, name='listar_clientes'),
    path('clientes/crearClientes/', views.crear_cliente, name='crear_cliente'),
    path('clientes/eliminarCliente/<int:id>/', views.eliminar_cliente, name='eliminar_cliente'),
    path('clientes/editarCliente/<int:id>/', views.editar_cliente, name='editar_cliente'),
    
     # TIENDAS
    path('tiendas/', views.listar_tiendas, name='listar_tiendas'),
    path('tiendas/crear/', views.crear_tienda, name='crear_tienda'),
    path('tiendas/editar/<int:id>/', views.editar_tienda, name='editar_tienda'),
    path('tiendas/eliminar/<int:id>/', views.eliminar_tienda, name='eliminar_tienda'),
    
    # COMPRAS
    path('compras/', views.listar_compras, name='listar_compras'),
    path('compras/crear/', views.crear_compra, name='crear_compra'),
    path('compras/editar/<int:id>/', views.editar_compra, name='editar_compra'),
    path('compras/eliminar/<int:id>/', views.eliminar_compra, name='eliminar_compra'),
]