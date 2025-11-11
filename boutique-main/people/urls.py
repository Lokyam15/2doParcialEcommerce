from rest_framework.routers import DefaultRouter
from .views import PersonaViewSet, DireccionViewSet

router = DefaultRouter()
router.register(r"personas", PersonaViewSet, basename="persona")
router.register(r"direcciones", DireccionViewSet, basename="direccion")
urlpatterns = router.urls
