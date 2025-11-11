from rest_framework.routers import DefaultRouter
from .views import MovimientoViewSet, ProveedorViewSet, NotaIngresoViewSet

router = DefaultRouter()
router.register(r"movimientos", MovimientoViewSet, basename="movimiento")
router.register(r"proveedores", ProveedorViewSet, basename="proveedor")
router.register(r"notas-ingreso", NotaIngresoViewSet, basename="nota-ingreso")

urlpatterns = router.urls
