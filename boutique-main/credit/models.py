from django.db import models
from django.core.exceptions import ValidationError
from sales.models import NotaVenta, Pago

ESTADO_CUOTA = (
    ("VIGENTE","VIGENTE"),
    ("PARCIAL","PARCIAL"),
    ("PAGADA","PAGADA"),
    ("VENCIDA","VENCIDA"),
    ("CONDONADA","CONDONADA"),
)

ESTADO_CREDITO = (
    ("APROBADO","APROBADO"),
    ("RECHAZADO","RECHAZADO"),
    ("VIGENTE","VIGENTE"),
    ("CANCELADO","CANCELADO"),
    ("VENCIDO","VENCIDO"),
)
PERIODICIDAD = (("DIARIO","DIARIO"),("QUINCENAL","QUINCENAL"),("MENSUAL","MENSUAL"))


class Credito(models.Model):
    nota_venta = models.OneToOneField(NotaVenta, on_delete=models.CASCADE, related_name="credito")
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    cuotas = models.PositiveIntegerField()
    periodicidad = models.CharField(max_length=10, choices=PERIODICIDAD)
    estado = models.CharField(max_length=10, choices=ESTADO_CREDITO, default="VIGENTE")
    periodicidad = models.CharField(max_length=10, choices=PERIODICIDAD, default="MENSUAL")
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "credito"

class Cuota(models.Model):
    credito = models.ForeignKey(Credito, on_delete=models.CASCADE, related_name="cuotas_detalle")
    numero = models.PositiveIntegerField()
    fecha_vencimiento = models.DateField()
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    estado = models.CharField(max_length=15, choices=ESTADO_CUOTA, default="VIGENTE")
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "cuota"
        unique_together = ("credito","numero")

class PagoCuota(models.Model):
    cuota = models.ForeignKey(Cuota, on_delete=models.CASCADE, related_name="pagos")
    pago = models.ForeignKey(Pago, on_delete=models.PROTECT, related_name="aplicaciones_cuota")
    monto_aplicado = models.DecimalField(max_digits=12, decimal_places=2)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "pago_cuota"

    def clean(self):
        if self.monto_aplicado <= 0:
            raise ValidationError("El monto aplicado debe ser > 0")
