from django.contrib import admin
from .models import Empleado, Cliente, Atraccion, Boleto, RestTienda

@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ('id_emp', 'nombre', 'apellido', 'puesto', 'tipo_asignacion', 'atraccion', 'local')
    list_filter = ('tipo_asignacion',)

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id_cli', 'nombre', 'apellido', 'telefono', 'correo', 'fecha_reg')

@admin.register(Atraccion)
class AtraccionAdmin(admin.ModelAdmin):
    list_display = ('id_atr', 'nombre', 'tipo', 'capacidad', 'estado')

@admin.register(Boleto)
class BoletoAdmin(admin.ModelAdmin):
    list_display = ('id_bol', 'tipo', 'precio', 'fecha_com', 'metodo_pago', 'cliente')

@admin.register(RestTienda)
class RestTiendaAdmin(admin.ModelAdmin):
    list_display = ('id_local', 'nombre', 'tipo', 'ubicacion', 'horario')
