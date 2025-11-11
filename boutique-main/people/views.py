from rest_framework.viewsets import ModelViewSet
from .models import Persona, Direccion
from .serializers import PersonaSer, DireccionSer

class PersonaViewSet(ModelViewSet):
    queryset = Persona.objects.all()
    serializer_class = PersonaSer
    filterset_fields = ["tipo","estado"]
    search_fields = ["nombres","apellidos","email","telefono"]

class DireccionViewSet(ModelViewSet):
    queryset = Direccion.objects.select_related("persona").all()
    serializer_class = DireccionSer
    filterset_fields = ["persona","estado","principal"]
