from django.db import models
from catalog.models import ProductoVariante
from django.core.exceptions import ValidationError
from people.models import Persona, Direccion

ESTADO_VENTA = (("BORRADOR","BORRADOR"),("PAGADA","PAGADA"),("ENVIADA","ENVIADA"),("ANULADA","ANULADA"))

class NotaVenta(models.Model):
    persona = models.ForeignKey(Persona, on_delete=models.PROTECT, related_name="ventas", null=True, blank=True)
    direccion = models.ForeignKey(Direccion, on_delete=models.PROTECT, null=True, blank=True)
    codigo = models.CharField(max_length=20, unique=True)
    estado = models.CharField(max_length=10, choices=ESTADO_VENTA, default="BORRADOR")
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "nota_venta"

class NotaDetalle(models.Model):
    nota_venta = models.ForeignKey(NotaVenta, on_delete=models.CASCADE, related_name="detalles")
    producto_variante = models.ForeignKey(ProductoVariante, on_delete=models.PROTECT)
    cantidad = models.IntegerField()
    precio_unitario = models.DecimalField(max_digits=12, decimal_places=2)
    descuento = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def save(self, *a, **kw):
        self.subtotal = (self.cantidad * self.precio_unitario) - self.descuento
        super().save(*a, **kw)

    class Meta:
        db_table = "nota_detalle"



METODO_PAGO = (
    ("EFECTIVO","EFECTIVO"),
    ("TRANSFERENCIA","TRANSFERENCIA"),
    ("TARJETA","TARJETA"),
)

ESTADO_PAGO = (
    ("PENDIENTE","PENDIENTE"),
    ("CONFIRMADO","CONFIRMADO"),
    ("ANULADO","ANULADO"),
)

class Pago(models.Model):
    nota_venta = models.ForeignKey(NotaVenta, on_delete=models.CASCADE, related_name="pagos")
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    metodo = models.CharField(max_length=15, choices=METODO_PAGO, default="EFECTIVO")
    estado = models.CharField(max_length=12, choices=ESTADO_PAGO, default="PENDIENTE")
    referencia = models.CharField(max_length=60, blank=True, null=True)  # nro transacción
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "pago"

    def clean(self):
        if self.monto <= 0:
            raise ValidationError("Monto de pago debe ser > 0")
