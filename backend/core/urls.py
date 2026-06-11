from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from core.views import index

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # JWT Auth login
    path('api/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/login/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Include other API urls
    path('api/', include('api.urls')),
    
    # Catch-all fallback for React client router
    re_path(r'^.*$', index, name='index'),
]
