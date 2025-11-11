from rest_framework.routers import DefaultRouter
from .views import OpinionViewSet

router = DefaultRouter()
router.register(r"opiniones", OpinionViewSet, basename="opinion")
urlpatterns = router.urls
