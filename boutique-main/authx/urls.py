from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework_simplejwt.views import TokenObtainPairView
from .views import user_info, register, UserViewSet
from .api import GroupViewSet, PermissionViewSet
from .serializers import EmailTokenObtainPairSerializer

app_name = "authx"

class EmailTokenObtainPairView(TokenObtainPairView):
    serializer_class = EmailTokenObtainPairSerializer

# Router para los ViewSets
router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'groups', GroupViewSet, basename='group')
router.register(r'permissions', PermissionViewSet, basename='permission')

urlpatterns = [
    path("login/", EmailTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("user-info/", user_info, name="user_info"),
    path("register/", register, name="register"),
    
    # Incluir rutas del router (CRUD de usuarios)
    path("", include(router.urls)),
]
