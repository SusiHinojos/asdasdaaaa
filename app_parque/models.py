from django.db import models

# ==========================================
# MODELO: ATRACCIÓN
# ==========================================
class Atraccion(models.Model):
    id_atr = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)
    tipo = models.CharField(max_length=50)
    capacidad = models.IntegerField()
    estado = models.CharField(max_length=100)
    altura_min = models.DecimalField(max_digits=3, decimal_places=2)

    def __str__(self):
        return self.nombre


# ==========================================
# MODELO: TIENDAS / RESTAURANTES
# ==========================================
class RestTienda(models.Model):
    id_local = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)
    tipo = models.CharField(
        max_length=30,
        choices=[
            ("Restaurante", "Restaurante"),
            ("Tienda", "Tienda")
        ]
    )
    ubicacion = models.CharField(max_length=50)
    horario = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre


# ==========================================
# MODELO: CLIENTE
# ==========================================
class Cliente(models.Model):
    id_cli = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    telefono = models.CharField(max_length=15)
    correo = models.CharField(max_length=50)
    fecha_reg = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


# ==========================================
# MODELO: EMPLEADO
# ==========================================
class Empleado(models.Model):
    id_emp = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    puesto = models.CharField(max_length=40)
    telefono = models.CharField(max_length=15)
    salario = models.DecimalField(max_digits=8, decimal_places=2)

    tipo_asignacion = models.CharField(
        max_length=20,
        choices=[
            ('ATR', 'Atracción'),
            ('LOC', 'Local'),
        ]
    )

    # FK opcionales según lo que el empleado atienda
    atraccion = models.ForeignKey(Atraccion, null=True, blank=True, on_delete=models.SET_NULL)
    local = models.ForeignKey(RestTienda, null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


# ==========================================
# MODELO: BOLETO
# ==========================================
class Boleto(models.Model):
    id_bol = models.AutoField(primary_key=True)
    tipo = models.CharField(max_length=30)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    fecha_com = models.DateField()
    metodo_pago = models.CharField(max_length=50)

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)

    def __str__(self):
        return f"Boleto {self.id_bol} - {self.tipo}"
