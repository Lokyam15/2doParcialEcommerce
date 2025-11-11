from rest_framework.routers import DefaultRouter
from .views import CategoriaViewSet, ProductoViewSet, ProductoVarianteViewSet, ProductoImagenViewSet

router = DefaultRouter()
router.register(r"categorias", CategoriaViewSet, basename="categoria")
router.register(r"productos", ProductoViewSet, basename="producto")
router.register(r"variantes", ProductoVarianteViewSet, basename="producto-variante")
router.register(r"imagenes", ProductoImagenViewSet, basename="producto-imagen")

urlpatterns = router.urls
