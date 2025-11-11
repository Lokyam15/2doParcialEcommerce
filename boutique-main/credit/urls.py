from rest_framework.routers import DefaultRouter
from .views import CreditoViewSet, CuotaViewSet, PagoCuotaViewSet

router = DefaultRouter()
router.register(r"creditos", CreditoViewSet, basename="credito")
router.register(r"cuotas",   CuotaViewSet, basename="cuota")
router.register(r"pago-cuotas", PagoCuotaViewSet, basename="pago-cuota")
urlpatterns = router.urls
