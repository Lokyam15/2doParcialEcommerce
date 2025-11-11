from rest_framework import serializers
from .models import Movimiento, Proveedor, NotaIngreso

class ProveedorSer(serializers.ModelSerializer):
    class Meta: model = Proveedor; fields = "__all__"

class NotaIngresoSer(serializers.ModelSerializer):
    class Meta: model = NotaIngreso; fields = "__all__"

class MovimientoSer(serializers.ModelSerializer):
    class Meta: model = Movimiento; fields = "__all__"
