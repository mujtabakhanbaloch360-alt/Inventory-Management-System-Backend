from django.contrib import admin
from django.urls import path, include
from inventory.views import CustomAuthTokenByEmail

urlpatterns = [
    path('admin/', admin.site.urls),

    # ✅ Login API
    path('api/login/', CustomAuthTokenByEmail.as_view(), name='api_login'),

    # ✅ Inventory APIs
    path('api/', include('inventory.urls')),
]
