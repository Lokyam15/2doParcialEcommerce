from django.db import models
from people.models import Persona
from catalog.models import ProductoVariante

ESTADO_CARRITO = (("CREADO","CREADO"),("CONVERTIDO","CONVERTIDO"),("ABANDONADO","ABANDONADO"))

class Carrito(models.Model):
    persona = models.ForeignKey(Persona, on_delete=models.PROTECT, related_name="carritos")
    estado = models.CharField(max_length=12, choices=ESTADO_CARRITO, default="CREADO")
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "carrito"

class CarritoItem(models.Model):
    carrito = models.ForeignKey(Carrito, on_delete=models.CASCADE, related_name="items")
    producto_variante = models.ForeignKey(ProductoVariante, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField()
    precio = models.DecimalField(max_digits=12, decimal_places=2)   # precio al momento
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        db_table = "carrito_item"

    def save(self, *args, **kwargs):
        self.subtotal = self.cantidad * self.precio
        super().save(*args, **kwargs)
