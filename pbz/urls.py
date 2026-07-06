from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, BranchViewSet, ServiceViewSet, CustomerViewSet

router = DefaultRouter()

router.register(r'categories', CategoryViewSet)
router.register(r'branches', BranchViewSet)
router.register(r'services', ServiceViewSet)
router.register(r'customers', CustomerViewSet)

urlpatterns = [
    path('', include(router.urls)),
]