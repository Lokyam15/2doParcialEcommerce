from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    path("api/schema/",
         SpectacularAPIView.as_view(authentication_classes=[], permission_classes=[]),
         name="schema"),
    path("api/docs/",
         SpectacularSwaggerView.as_view(url_name="schema",
                                        authentication_classes=[], permission_classes=[]),
         name="swagger-ui"),

    # tus rutas reales bajo /api/v1/...
    path("api/v1/auth/",     include("authx.urls")),
    path("api/v1/catalog/",  include("catalog.urls")),
    path("api/v1/inventory/",include("inventory.urls")),
    path("api/v1/sales/",    include("sales.urls")),
    path("api/v1/people/",   include("people.urls")),
    path("api/v1/cart/",     include("cart.urls")),
    path("api/v1/shipping/", include("shipping.urls")),
    path("api/v1/reviews/",  include("reviews.urls")),
    path("api/v1/reports/",  include("reports.urls")),
    path("api/v1/config/",   include("configx.urls")),
]

# Servir archivos media en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
