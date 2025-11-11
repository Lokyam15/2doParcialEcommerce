from rest_framework.viewsets import ModelViewSet
from .models import Envio
from .serializers import EnvioSer

class EnvioViewSet(ModelViewSet):
    queryset = Envio.objects.select_related("nota_venta").all()
    serializer_class = EnvioSer
    filterset_fields = ["estado","nota_venta"]
