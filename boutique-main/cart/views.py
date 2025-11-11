from rest_framework.viewsets import ModelViewSet
from .models import Carrito, CarritoItem
from .serializers import CarritoSer, CarritoItemSer

class CarritoViewSet(ModelViewSet):
    queryset = Carrito.objects.all()
    serializer_class = CarritoSer
    filterset_fields = ["persona","estado"]

class CarritoItemViewSet(ModelViewSet):
    queryset = CarritoItem.objects.select_related("carrito","producto_variante").all()
    serializer_class = CarritoItemSer
    filterset_fields = ["carrito","producto_variante"]
