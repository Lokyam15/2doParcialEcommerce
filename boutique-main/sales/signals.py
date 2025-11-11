from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models import Sum
from .models import Pago, NotaVenta

@receiver(post_save, sender=Pago)
def actualizar_estado_venta_por_pago(sender, instance: Pago, created, **kwargs):
    # si hay pagos confirmados que cubren el total -> venta PAGADA (si no está ANULADA)
    venta = instance.nota_venta
    if venta.estado == "ANULADA":
        return
    total_confirmado = venta.pagos.filter(estado="CONFIRMADO").aggregate(s=Sum("monto"))["s"] or 0
    if total_confirmado >= venta.total:
        if venta.estado != "ENVIADA":  # si ya se envió, no cambies a PAGADA
            venta.estado = "PAGADA"
            venta.save(update_fields=["estado"])
