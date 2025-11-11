from rest_framework import serializers
from .models import Carrito, CarritoItem

class CarritoItemSer(serializers.ModelSerializer):
    class Meta: model = CarritoItem; fields = "__all__"

class CarritoSer(serializers.ModelSerializer):
    items = CarritoItemSer(many=True, read_only=True)
    class Meta: model = Carrito; fields = "__all__"
