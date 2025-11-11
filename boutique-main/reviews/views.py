from rest_framework.viewsets import ModelViewSet
from .models import Opinion
from .serializers import OpinionSer

class OpinionViewSet(ModelViewSet):
    queryset = Opinion.objects.select_related("usuario","producto").all()
    serializer_class = OpinionSer
    filterset_fields = ["producto","estado","usuario"]
    search_fields = ["comentario"]
