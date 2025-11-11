from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models import Sum
from .models import PagoCuota

@receiver(post_save, sender=PagoCuota)
def actualizar_estado_cuota(sender, instance: PagoCuota, created, **kwargs):
    if not created: return
    cuota = instance.cuota
    total = cuota.pagos.aggregate(s=Sum("monto_aplicado"))["s"] or 0
    if total >= cuota.monto:
        nuevo = "PAGADA"
    elif total > 0:
        nuevo = "PARCIAL"
    else:
        nuevo = "VIGENTE"
    if cuota.estado != nuevo:
        cuota.estado = nuevo
        cuota.save(update_fields=["estado"])