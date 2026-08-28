from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import *

# Router
router = DefaultRouter()

router.register(
    r"customers",
    CustomerViewSet,
    basename="customer",
)

router.register(
    r"categories",
    CategoryViewSet,
    basename="category",
)

router.register(
    r"branches",
    BranchViewSet,
    basename="branch",
)

router.register(
    r"services",
    ServiceViewSet,
    basename="service",
)

router.register(
    r"atms",
    ATMViewSet,
    basename="atm"
)

# URL patterns
urlpatterns = [
    # Customer Authentication
    path(
        "customer/login/",
        CustomerLoginView.as_view(),
        name="customer-login",
    ),
    path(
        "customer/logout/",
        CustomerLogoutView.as_view(),
        name="customer-logout",
    ),
    path(
        "admin/login/",
        AdminLoginView.as_view(),
        name="admin-login",
    ),

    # API endpoints
    path("", include(router.urls)),
]