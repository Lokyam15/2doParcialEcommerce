from rest_framework.routers import DefaultRouter
from .views import NotaVentaViewSet,PagoViewSet

router = DefaultRouter()
router.register(r"ventas", NotaVentaViewSet, basename="venta")
router.register(r"pagos",  PagoViewSet, basename="pago")
urlpatterns = router.urls
