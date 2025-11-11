from rest_framework import serializers
from .models import Credito, Cuota, PagoCuota
from .services import generar_cronograma
from datetime import date

class CreditoCreateSer(serializers.ModelSerializer):
    primer_vencimiento = serializers.DateField(write_only=True, default=date.today)

    class Meta:
        model = Credito
        fields = ("id","nota_venta","monto","cuotas","tasa","primer_vencimiento")

    def create(self, data):
        primer_vto = data.pop("primer_vencimiento")
        credito = Credito.objects.create(**data)
        generar_cronograma(credito, primer_vto)
        return credito

class CreditoOutSer(serializers.ModelSerializer):
    class Meta:
        model = Credito
        fields = "__all__"

class CuotaSer(serializers.ModelSerializer):
    class Meta:
        model = Cuota
        fields = "__all__"

class PagoCuotaSer(serializers.ModelSerializer):
    class Meta:
        model = PagoCuota
        fields = "__all__"

    def validate(self, data):
        cuota = data["cuota"]
        if cuota.estado == "PAGADA":
            raise serializers.ValidationError("La cuota ya está PAGADA")
        return data
