from drf_spectacular.views import (SpectacularSwaggerView, SpectacularAPIView)
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(), name='docs'),

    path('api/', include('payments.urls')),
]
