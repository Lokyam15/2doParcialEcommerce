from django.db import models
from django.conf import settings
from catalog.models import Producto

ESTADO_REVIEW = (("PENDIENTE","PENDIENTE"),("APROBADA","APROBADA"),("RECHAZADA","RECHAZADA"))

class Opinion(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name="opiniones")
    rating = models.PositiveSmallIntegerField()  # 1..5
    comentario = models.TextField(blank=True, default="")
    estado = models.CharField(max_length=10, choices=ESTADO_REVIEW, default="PENDIENTE")
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "opinion"
        unique_together = ("usuario","producto")  # 1 review por usuario/producto (opcional)
