from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models import F
from .models import Movimiento
from catalog.models import ProductoVariante

@receiver(post_save, sender=Movimiento)
def ajustar_stock(sender, instance, created, **kwargs):
    if not created: return
    ProductoVariante.objects.filter(id=instance.producto_variante_id).update(
        stock=F("stock") + instance.cantidad
    )
