from rest_framework.viewsets import ModelViewSet
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from .models import Categoria, Producto, ProductoVariante, ProductoImagen
from .serializers import CategoriaSer, ProductoSer, ProductoVarianteSer, ProductoImagenSer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class CategoriaViewSet(ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSer
    permission_classes = [IsAuthenticatedOrReadOnly]
    search_fields = ["nombre"]
    ordering_fields = ["creado_en","nombre"]

class ProductoViewSet(ModelViewSet):
    queryset = Producto.objects.select_related("categoria").all()
    serializer_class = ProductoSer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filterset_fields = ["categoria","estado"]
    search_fields = ["nombre","descripcion"]
    ordering_fields = ["creado_en","nombre"]

class ProductoVarianteViewSet(ModelViewSet):
    queryset = ProductoVariante.objects.select_related("producto").all()
    serializer_class = ProductoVarianteSer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filterset_fields = ["producto","estado"]
    search_fields = ["sku"]

class ProductoImagenViewSet(ModelViewSet):
    queryset = ProductoImagen.objects.select_related("producto").all()
    serializer_class = ProductoImagenSer
    permission_classes = [IsAuthenticatedOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]  # Permite subir archivos
    
    def get_serializer_context(self):
        """Agrega el request al contexto para construir URLs absolutas"""
        context = super().get_serializer_context()
        context['request'] = self.request
        return context
