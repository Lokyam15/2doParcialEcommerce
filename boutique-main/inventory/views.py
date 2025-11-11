from rest_framework.viewsets import ModelViewSet
from .models import Movimiento, Proveedor, NotaIngreso
from .serializers import MovimientoSer, ProveedorSer, NotaIngresoSer

class ProveedorViewSet(ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSer

class NotaIngresoViewSet(ModelViewSet):
    queryset = NotaIngreso.objects.select_related("proveedor").all()
    serializer_class = NotaIngresoSer

class MovimientoViewSet(ModelViewSet):
    queryset = Movimiento.objects.select_related("producto_variante").all()
    serializer_class = MovimientoSer
    filterset_fields = ["tipo","producto_variante","nota_ingreso","nota_origen"]
