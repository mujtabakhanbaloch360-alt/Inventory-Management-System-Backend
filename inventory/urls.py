from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet,SellerViewSet, ItemViewSet, PurchaseViewSet, SaleViewSet,stats_view

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'sellers', SellerViewSet, basename='sellers')
router.register(r'items', ItemViewSet, basename='items')
router.register(r'purchases', PurchaseViewSet, basename='purchases')
router.register(r'sales', SaleViewSet, basename='sales')

urlpatterns = [
    path('', include(router.urls)),
    path('stats/', stats_view, name='stats'),

]
