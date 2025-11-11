from rest_framework import serializers
from .models import Persona, Direccion

class DireccionSer(serializers.ModelSerializer):
    class Meta: model = Direccion; fields = "__all__"

class PersonaSer(serializers.ModelSerializer):
    direcciones = DireccionSer(many=True, read_only=True)
    class Meta: model = Persona; fields = "__all__"
