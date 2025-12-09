from django.shortcuts import render, redirect, get_object_or_404
from .models import Empleado, Cliente, Atraccion, Boleto, RestTienda
from django.urls import reverse
from django.contrib import messages
from django.db import transaction
from datetime import datetime

# -------------------------
# Inicio
# -------------------------
def inicio(request):
    contexto = {
        'num_empleados': Empleado.objects.count(),
        'num_clientes': Cliente.objects.count(),
        'num_atracciones': Atraccion.objects.count(),
        'num_boletos': Boleto.objects.count(),
        'num_locales': RestTienda.objects.count(),
    }
    return render(request, 'inicio.html', contexto)


# -------------------------
# EMPLEADOS
# -------------------------
def ver_empleado(request):
    empleados = Empleado.objects.all().order_by('id_emp')
    return render(request, 'empleado/ver_empleado.html', {'empleados': empleados})


def agregar_empleado(request):
    # Se pasa la lista de Atracciones y Locales para que la plantilla pueda mostrarlas
    atracciones = Atraccion.objects.all().order_by('nombre')
    locales = RestTienda.objects.all().order_by('nombre')
    
    if request.method == 'POST':
        # Captura todos los campos del formulario POST
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        puesto = request.POST.get('puesto')
        telefono = request.POST.get('telefono')
        salario = request.POST.get('salario') or 0
        tipo_asignacion = request.POST.get('tipo_asignacion')
        
        atraccion_id = request.POST.get('atraccion')
        local_id = request.POST.get('local')

        # Manejo de claves foráneas
        atraccion = None
        local = None
        
        # OBTENER OBJETOS (Solo si el tipo de asignación coincide)
        if tipo_asignacion == 'ATR' and atraccion_id:
            try:
                atraccion = Atraccion.objects.get(pk=int(atraccion_id))
            except Atraccion.DoesNotExist:
                pass
        
        if tipo_asignacion == 'LOC' and local_id:
            try:
                local = RestTienda.objects.get(pk=int(local_id))
            except RestTienda.DoesNotExist:
                pass

        # Crea y guarda la nueva instancia del modelo
        empleado = Empleado(
            nombre=nombre,
            apellido=apellido,
            puesto=puesto,
            telefono=telefono,
            salario=salario,
            tipo_asignacion=tipo_asignacion,
            atraccion=atraccion,
            local=local
        )
        empleado.save()

        messages.success(request, 'Empleado registrado.')
        return redirect('app_parque:ver_empleado') 
    
    contexto = {
        'atracciones': atracciones,
        'locales': locales
    }
    return render(request, 'empleado/agregar_empleado.html', contexto)


def actualizar_empleado(request, id_emp):
    empleado = get_object_or_404(Empleado, id_emp=id_emp)
    atracciones = Atraccion.objects.all().order_by('nombre')
    locales = RestTienda.objects.all().order_by('nombre')

    if request.method == 'POST':
        empleado.nombre = request.POST.get('nombre')
        empleado.apellido = request.POST.get('apellido')
        empleado.puesto = request.POST.get('puesto')
        empleado.telefono = request.POST.get('telefono')
        empleado.salario = request.POST.get('salario') or 0
        empleado.tipo_asignacion = request.POST.get('tipo_asignacion')

        atraccion_id = request.POST.get('atraccion')
        local_id = request.POST.get('local')

        if empleado.tipo_asignacion == 'ATR':
            empleado.atraccion = Atraccion.objects.get(pk=int(atraccion_id)) if atraccion_id else None
            empleado.local = None
        elif empleado.tipo_asignacion == 'LOC':
            empleado.local = RestTienda.objects.get(pk=int(local_id)) if local_id else None
            empleado.atraccion = None
        else:
            empleado.atraccion = None
            empleado.local = None

        empleado.save()
        messages.success(request, 'Empleado actualizado.')
        return redirect('app_parque:ver_empleado')

    return render(request, 'empleado/actualizar_empleado.html', {
        'empleado': empleado,
        'atracciones': atracciones,
        'locales': locales
    })


def borrar_empleado(request, id_emp):
    empleado = get_object_or_404(Empleado, id_emp=id_emp)
    if request.method == 'POST':
        empleado.delete()
        messages.success(request, 'Empleado eliminado.')
        return redirect('app_parque:ver_empleado')
    return render(request, 'empleado/borrar_empleado.html', {'empleado': empleado})


# -------------------------
# CLIENTES
# -------------------------

def ver_cliente(request):
    clientes = Cliente.objects.all() 
    contexto = {
        'clientes': clientes 
    }
    return render(request, 'cliente/ver_cliente.html', contexto)


def agregar_cliente(request):
    if request.method == 'POST':
        # Captura todos los campos del modelo Cliente
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        telefono = request.POST.get('telefono')
        correo = request.POST.get('correo')

        Cliente.objects.create(
            nombre=nombre,
            apellido=apellido,
            telefono=telefono,
            correo=correo
        )
        messages.success(request, 'Cliente registrado.')
        # CORREGIDO: Usar el nombre de URL con namespace
        return redirect('app_parque:ver_cliente')

    return render(request, 'cliente/agregar_cliente.html')


def actualizar_cliente(request, id_cli):
    cliente = get_object_or_404(Cliente, id_cli=id_cli)
    if request.method == 'POST':
        cliente.nombre = request.POST.get('nombre')
        cliente.apellido = request.POST.get('apellido')
        cliente.telefono = request.POST.get('telefono')
        cliente.correo = request.POST.get('correo')
        cliente.save()
        messages.success(request, 'Cliente actualizado.')
        return redirect('app_parque:ver_cliente')
    return render(request, 'cliente/actualizar_cliente.html', {'cliente': cliente})


def borrar_cliente(request, id_cli):
    cliente = get_object_or_404(Cliente, id_cli=id_cli)
    if request.method == 'POST':
        cliente.delete()
        messages.success(request, 'Cliente eliminado.')
        return redirect('app_parque:ver_cliente')
    return render(request, 'cliente/borrar_cliente.html', {'cliente': cliente})


# -------------------------
# ATRACCIONES
# -------------------------
def ver_atraccion(request):
    atracciones = Atraccion.objects.all().order_by('id_atr')
    return render(request, 'atraccion/ver_atraccion.html', {'atracciones': atracciones})


# En views.py
def agregar_atraccion(request):
    # Pasa la lista de empleados para la asignación (solo si el campo está en la plantilla)
    empleados = Empleado.objects.all().order_by('nombre') 
    
    if request.method == 'POST':
        # ... (código POST de Atracción se mantiene) ...
        nombre = request.POST.get('nombre')
        tipo = request.POST.get('tipo')
        capacidad = request.POST.get('capacidad') or 0
        estado = request.POST.get('estado')
        altura_min = request.POST.get('altura_min') or 0
        empleado_id = request.POST.get('empleado_encargado') 

        atr = Atraccion(
            nombre=nombre, 
            tipo=tipo, 
            capacidad=int(capacidad), 
            estado=estado, 
            altura_min=altura_min
        )
        atr.save()

        # Si se escogió empleado encargado, asignar el empleado a esta atracción.
        if empleado_id:
            try:
                emp = Empleado.objects.get(pk=int(empleado_id))
                # Remover asignación anterior (si existe)
                Empleado.objects.filter(atraccion=atr).update(atraccion=None, tipo_asignacion='')
                
                emp.atraccion = atr
                emp.tipo_asignacion = 'ATR'
                emp.local = None
                emp.save()
            except Empleado.DoesNotExist:
                 messages.error(request, 'Empleado no encontrado.')


        messages.success(request, 'Atracción creada.')
        return redirect('app_parque:ver_atraccion')

    # Al hacer GET, pasamos la lista de empleados.
    return render(request, 'atraccion/agregar_atraccion.html', {'empleados': empleados})


def actualizar_atraccion(request, id_atr):
    atr = get_object_or_404(Atraccion, id_atr=id_atr)
    empleados_atr = Empleado.objects.filter(tipo_asignacion='ATR').order_by('nombre')
    if request.method == 'POST':
        atr.nombre = request.POST.get('nombre')
        atr.tipo = request.POST.get('tipo')
        atr.capacidad = int(request.POST.get('capacidad') or 0)
        atr.estado = request.POST.get('estado')
        atr.altura_min = request.POST.get('altura_min') or 0
        atr.save()

        empleado_id = request.POST.get('empleado_encargado')
        # remover asignación anterior (si existía) y asignar nuevo
        # Primero quitar la asignación de cualquier empleado que tenga atraccion = atr
        Empleado.objects.filter(atraccion=atr).update(atraccion=None, tipo_asignacion='')
        if empleado_id:
            emp = Empleado.objects.get(pk=int(empleado_id))
            emp.atraccion = atr
            emp.tipo_asignacion = 'ATR'
            emp.local = None
            emp.save()

        messages.success(request, 'Atracción actualizada.')
        return redirect('app_parque:ver_atraccion')

    # buscar empleado encargado (si hay alguno)
    empleado_encargado = Empleado.objects.filter(atraccion=atr).first()
    return render(request, 'atraccion/actualizar_atraccion.html', {
        'atraccion': atr,
        'empleados_atr': empleados_atr,
        'empleado_encargado': empleado_encargado
    })


def borrar_atraccion(request, id_atr):
    atr = get_object_or_404(Atraccion, id_atr=id_atr)
    if request.method == 'POST':
        # quitar asignaciones de empleados que apuntan aquí
        Empleado.objects.filter(atraccion=atr).update(atraccion=None, tipo_asignacion='')
        atr.delete()
        messages.success(request, 'Atracción eliminada.')
        return redirect('app_parque:ver_atraccion')
    return render(request, 'atraccion/borrar_atraccion.html', {'atraccion': atr})


# -------------------------
# LOCALES (RestTienda)
# -------------------------
def ver_local(request):
    locales = RestTienda.objects.all().order_by('id_local')
    return render(request, 'local/ver_local.html', {'locales': locales})


def agregar_local(request):
    # Se mantienen los empleados_loc por si la plantilla de edición los usa
    empleados_loc = Empleado.objects.filter(tipo_asignacion='LOC').order_by('nombre')
    
    if request.method == 'POST':
        # Captura todos los campos del modelo RestTienda
        nombre = request.POST.get('nombre')
        tipo = request.POST.get('tipo')
        ubicacion = request.POST.get('ubicacion')
        horario = request.POST.get('horario')
        
        # empleado_id = request.POST.get('empleado_encargado') # Campo del formulario anterior

        local = RestTienda(
            nombre=nombre, 
            tipo=tipo, 
            ubicacion=ubicacion, 
            horario=horario
        )
        local.save()

        # NOTE: Si deseas seguir asignando el empleado al local DESDE aquí,
        # necesitarías pasar la lista de empleados a la plantilla y descomentar la lógica
        # if empleado_id:
        #     emp = Empleado.objects.get(pk=int(empleado_id))
        #     emp.local = local
        #     emp.tipo_asignacion = 'LOC'
        #     emp.atraccion = None
        #     emp.save()

        messages.success(request, 'Local creado.')
        return redirect('app_parque:ver_local')

    return render(request, 'local/agregar_local.html', {'empleados_loc': empleados_loc})


def actualizar_local(request, id_local):
    local = get_object_or_404(RestTienda, id_local=id_local)
    empleados_loc = Empleado.objects.filter(tipo_asignacion='LOC').order_by('nombre')
    if request.method == 'POST':
        local.nombre = request.POST.get('nombre')
        local.tipo = request.POST.get('tipo')
        local.ubicacion = request.POST.get('ubicacion')
        local.horario = request.POST.get('horario')
        local.save()

        empleado_id = request.POST.get('empleado_encargado')
        # Quitar asignación previa
        Empleado.objects.filter(local=local).update(local=None, tipo_asignacion='')
        if empleado_id:
            emp = Empleado.objects.get(pk=int(empleado_id))
            emp.local = local
            emp.tipo_asignacion = 'LOC'
            emp.atraccion = None
            emp.save()

        messages.success(request, 'Local actualizado.')
        return redirect('app_parque:ver_local')

    empleado_encargado = Empleado.objects.filter(local=local).first()
    return render(request, 'local/actualizar_local.html', {
        'local': local,
        'empleados_loc': empleados_loc,
        'empleado_encargado': empleado_encargado
    })


def borrar_local(request, id_local):
    local = get_object_or_404(RestTienda, id_local=id_local)
    if request.method == 'POST':
        Empleado.objects.filter(local=local).update(local=None, tipo_asignacion='')
        local.delete()
        messages.success(request, 'Local eliminado.')
        return redirect('app_parque:ver_local')
    return render(request, 'local/borrar_local.html', {'local': local})


# -------------------------
# BOLETOS
# -------------------------
def ver_boleto(request):
    boletos = Boleto.objects.all().order_by('id_bol')
    return render(request, 'boleto/ver_boleto.html', {'boletos': boletos})


def agregar_boleto(request):
    clientes = Cliente.objects.all().order_by('nombre')
    if request.method == 'POST':
        # Captura todos los campos del modelo Boleto
        tipo = request.POST.get('tipo')
        precio = request.POST.get('precio') or 0
        fecha_com = request.POST.get('fecha_com') or datetime.now().date()
        metodo_pago = request.POST.get('metodo_pago')
        cliente_id = request.POST.get('cliente')

        boleto = Boleto(
            tipo=tipo,
            precio=precio,
            fecha_com=fecha_com,
            metodo_pago=metodo_pago,
            cliente_id=int(cliente_id) if cliente_id else None
        )
        boleto.save()
        messages.success(request, 'Boleto registrado.')
        return redirect('app_parque:ver_boleto')

    return render(request, 'boleto/agregar_boleto.html', {'clientes': clientes})


def actualizar_boleto(request, id_bol):
    boleto = get_object_or_404(Boleto, id_bol=id_bol)
    clientes = Cliente.objects.all().order_by('nombre')
    if request.method == 'POST':
        boleto.tipo = request.POST.get('tipo')
        boleto.precio = request.POST.get('precio') or 0
        boleto.fecha_com = request.POST.get('fecha_com') or boleto.fecha_com
        boleto.metodo_pago = request.POST.get('metodo_pago')
        cliente_id = request.POST.get('cliente')
        boleto.cliente_id = int(cliente_id) if cliente_id else None
        boleto.save()
        messages.success(request, 'Boleto actualizado.')
        return redirect('app_parque:ver_boleto')

    return render(request, 'boleto/actualizar_boleto.html', {'boleto': boleto, 'clientes': clientes})


def borrar_boleto(request, id_bol):
    boleto = get_object_or_404(Boleto, id_bol=id_bol)
    if request.method == 'POST':
        boleto.delete()
        messages.success(request, 'Boleto eliminado.')
        return redirect('app_parque:ver_boleto')
    return render(request, 'boleto/borrar_boleto.html', {'boleto': boleto})