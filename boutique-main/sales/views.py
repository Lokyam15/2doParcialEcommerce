from rest_framework import viewsets, mixins
from .models import NotaVenta, Pago
from .serializers import VentaCreateSer, VentaOutSer, PagoSer

class NotaVentaViewSet(viewsets.GenericViewSet, mixins.CreateModelMixin, mixins.RetrieveModelMixin, mixins.ListModelMixin):
    queryset = NotaVenta.objects.all()
    def get_serializer_class(self):
        return VentaCreateSer if self.action == "create" else VentaOutSer




class PagoViewSet(viewsets.ModelViewSet):
    queryset = Pago.objects.select_related("nota_venta").all()
    serializer_class = PagoSer
    filterset_fields = ["nota_venta","estado","metodo"]
