from rest_framework import viewsets
from .models import Credito, Cuota, PagoCuota
from .serializers import CreditoCreateSer, CreditoOutSer, CuotaSer, PagoCuotaSer

class CreditoViewSet(viewsets.ModelViewSet):
    queryset = Credito.objects.select_related("nota_venta").all()
    def get_serializer_class(self):
        return CreditoCreateSer if self.action in ("create","update","partial_update") else CreditoOutSer

class CuotaViewSet(viewsets.ModelViewSet):
    queryset = Cuota.objects.select_related("credito").all()
    serializer_class = CuotaSer
    filterset_fields = ["credito","estado","fecha_vencimiento"]

class PagoCuotaViewSet(viewsets.ModelViewSet):
    queryset = PagoCuota.objects.select_related("cuota","pago").all()
    serializer_class = PagoCuotaSer
    filterset_fields = ["cuota","pago"]
