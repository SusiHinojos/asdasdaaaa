from django.urls import path
from . import views

app_name = 'app_parque'

urlpatterns = [
    path('', views.inicio, name='inicio'),

    # Empleados
    path('empleado/agregar/', views.agregar_empleado, name='agregar_empleado'),
    path('empleado/', views.ver_empleado, name='ver_empleado'),
    path('empleado/actualizar/<int:id_emp>/', views.actualizar_empleado, name='actualizar_empleado'),
    path('empleado/borrar/<int:id_emp>/', views.borrar_empleado, name='borrar_empleado'),

    # Clientes
    path('cliente/agregar/', views.agregar_cliente, name='agregar_cliente'),
    path('cliente/', views.ver_cliente, name='ver_cliente'),
    path('cliente/actualizar/<int:id_cli>/', views.actualizar_cliente, name='actualizar_cliente'),
    path('cliente/borrar/<int:id_cli>/', views.borrar_cliente, name='borrar_cliente'),

    # Atracciones
    path('atraccion/agregar/', views.agregar_atraccion, name='agregar_atraccion'),
    path('atraccion/', views.ver_atraccion, name='ver_atraccion'),
    path('atraccion/actualizar/<int:id_atr>/', views.actualizar_atraccion, name='actualizar_atraccion'),
    path('atraccion/borrar/<int:id_atr>/', views.borrar_atraccion, name='borrar_atraccion'),

    # Boletos
    path('boleto/agregar/', views.agregar_boleto, name='agregar_boleto'),
    path('boleto/', views.ver_boleto, name='ver_boleto'),
    path('boleto/actualizar/<int:id_bol>/', views.actualizar_boleto, name='actualizar_boleto'),
    path('boleto/borrar/<int:id_bol>/', views.borrar_boleto, name='borrar_boleto'),

    # Locales (RestTienda)
    path('local/agregar/', views.agregar_local, name='agregar_local'),
    path('local/', views.ver_local, name='ver_local'),
    path('local/actualizar/<int:id_local>/', views.actualizar_local, name='actualizar_local'),
    path('local/borrar/<int:id_local>/', views.borrar_local, name='borrar_local'),
]
