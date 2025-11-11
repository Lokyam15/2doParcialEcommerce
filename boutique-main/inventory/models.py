from django.db import models
from catalog.models import ProductoVariante

TIPO_MOV = (
    ("VENTA", "VENTA"),
    ("INGRESO", "INGRESO"),
    ("EGRESO", "EGRESO"),
    ("AJUSTE_POSITIVO", "AJUSTE_POSITIVO"),
    ("AJUSTE_NEGATIVO", "AJUSTE_NEGATIVO")
)
ESTADO = (('activo', 'Activo'), ('inactivo', 'Inactivo'))

class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    estado = models.CharField(max_length=10, choices=ESTADO, default='activo')
    direccion = models.CharField(max_length=200, blank=True, null=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)
    class Meta:
        db_table = 'proveedor'

    def __str__(self):
        return self.nombre

class NotaIngreso(models.Model):
    proveedor = models.ForeignKey(Proveedor, on_delete=models.PROTECT, related_name='notas_ingreso')
    codigo = models.CharField(max_length=50, unique=True)
    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    estado = models.CharField( choices=TIPO_MOV, default='INGRESO')
    observacion = models.TextField(blank=True, null=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'nota_ingreso'

class Movimiento(models.Model):
    producto_variante = models.ForeignKey(ProductoVariante, on_delete=models.PROTECT, related_name='movimientos')
    tipo = models.CharField(max_length=20, choices=TIPO_MOV)
    cantidad = models.IntegerField()
    nota_ingreso = models.ForeignKey(NotaIngreso, null=True, blank=True, on_delete=models.SET_NULL)
    nota_origen = models.CharField(max_length=20, blank=True, null=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'movimiento'
