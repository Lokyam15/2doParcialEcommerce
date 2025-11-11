from rest_framework import serializers
from .models import NotaVenta, NotaDetalle
from inventory.models import Movimiento
from .models import Pago


class DetalleInSer(serializers.Serializer):
    producto_variante = serializers.IntegerField()
    cantidad = serializers.IntegerField()
    precio_unitario = serializers.DecimalField(max_digits=12, decimal_places=2)

class VentaCreateSer(serializers.Serializer):
    codigo = serializers.CharField()
    items = DetalleInSer(many=True)

    def create(self, data):
        from django.db import transaction
        from catalog.models import ProductoVariante
        with transaction.atomic():
            venta = NotaVenta.objects.create(codigo=data["codigo"], estado="PAGADA")
            total = 0
            for it in data["items"]:
                NotaDetalle.objects.create(
                    nota_venta=venta,
                    producto_variante_id=it["producto_variante"],
                    cantidad=it["cantidad"],
                    precio_unitario=it["precio_unitario"],
                )
                total += it["cantidad"] * it["precio_unitario"]
                # movimiento de salida
                Movimiento.objects.create(
                    tipo="VENTA",
                    producto_variante_id=it["producto_variante"],
                    cantidad=-int(it["cantidad"]),
                    nota_origen=venta.codigo,
                )
            venta.total = total
            venta.save(update_fields=["total"])
            return venta

class VentaOutSer(serializers.ModelSerializer):
    class Meta: model = NotaVenta; fields = "__all__"




class PagoSer(serializers.ModelSerializer):
    class Meta:
        model = Pago
        fields = "__all__"

    def validate(self, data):
        venta = data["nota_venta"]
        if venta.estado == "ANULADA":
            raise serializers.ValidationError("No se puede pagar una venta ANULADA")
        return data
