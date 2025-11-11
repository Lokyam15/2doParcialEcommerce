from rest_framework.routers import DefaultRouter
from .views import CarritoViewSet, CarritoItemViewSet

router = DefaultRouter()
router.register(r"carritos", CarritoViewSet, basename="carrito")
router.register(r"items", CarritoItemViewSet, basename="carrito-item")
urlpatterns = router.urls
