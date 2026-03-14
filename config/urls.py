from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from vault.api_views import VaultSecretViewSet

router = DefaultRouter()
router.register(r'secrets', VaultSecretViewSet, basename='secret')

urlpatterns = [
    path('admin/',              admin.site.urls),
    path('accounts/',           include('accounts.urls')),
    path('vault/',              include('vault.urls')),
    # REST API
    path('api/',                include(router.urls)),
    path('api/token/',          TokenObtainPairView.as_view(),  name='token_obtain'),
    path('api/token/refresh/',  TokenRefreshView.as_view(),     name='token_refresh'),
]