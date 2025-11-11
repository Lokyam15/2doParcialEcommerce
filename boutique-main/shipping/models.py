from django.db import models
from sales.models import NotaVenta

ESTADO_ENVIO = (
    ("PENDIENTE","PENDIENTE"),
    ("PREPARANDO","PREPARANDO"),
    ("EN_RUTA","EN_RUTA"),
    ("ENTREGADO","ENTREGADO"),
    ("FALLIDO","FALLIDO"),
)

class Envio(models.Model):
    nota_venta = models.OneToOneField(NotaVenta, on_delete=models.CASCADE, related_name="envio")
    estado = models.CharField(max_length=12, choices=ESTADO_ENVIO, default="PENDIENTE")
    tracking = models.CharField(max_length=60, blank=True, null=True)
    observacion = models.TextField(blank=True, default="")
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "envio"
