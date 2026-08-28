from rest_framework import viewsets, status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
)
from rest_framework.response import Response
from rest_framework.views import APIView

from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
)

from .models import (
    Category,
    Branch,
    Service,
    Customer,
    ATM,
)

from .serializers import (
    CategorySerializer,
    BranchSerializer,
    ServiceSerializer,
    CustomerSerializer,
    CustomerLoginSerializer,
    CustomerLoginResponseSerializer,
    CustomerLogoutResponseSerializer,
    AdminLoginSerializer,
    AdminLoginResponseSerializer,
    ATMSerializer,
)


# ============================================================
# CATEGORY
# ============================================================

@extend_schema_view(
    list=extend_schema(
        tags=["Categories"],
        summary="List all categories",
    ),

    retrieve=extend_schema(
        tags=["Categories"],
        summary="Get category by ID",
    ),

    create=extend_schema(
        tags=["Categories"],
        summary="Create a category",
    ),

    update=extend_schema(
        tags=["Categories"],
        summary="Update a category",
    ),

    partial_update=extend_schema(
        tags=["Categories"],
        summary="Partially update a category",
    ),

    destroy=extend_schema(
        tags=["Categories"],
        summary="Delete a category",
    ),
)
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# ============================================================
# BRANCH
# ============================================================

@extend_schema_view(
    list=extend_schema(
        tags=["Branches"],
        summary="List all PBZ branches",
    ),

    retrieve=extend_schema(
        tags=["Branches"],
        summary="Get branch by ID",
    ),

    create=extend_schema(
        tags=["Branches"],
        summary="Create a PBZ branch",
    ),

    update=extend_schema(
        tags=["Branches"],
        summary="Update a PBZ branch",
    ),

    partial_update=extend_schema(
        tags=["Branches"],
        summary="Partially update a PBZ branch",
    ),

    destroy=extend_schema(
        tags=["Branches"],
        summary="Delete a PBZ branch",
    ),
)
class BranchViewSet(viewsets.ModelViewSet):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer


# ============================================================
# SERVICE
# ============================================================

@extend_schema_view(
    list=extend_schema(
        tags=["Services"],
        summary="List all banking services",
    ),

    retrieve=extend_schema(
        tags=["Services"],
        summary="Get service by ID",
    ),

    create=extend_schema(
        tags=["Services"],
        summary="Create a banking service",
    ),

    update=extend_schema(
        tags=["Services"],
        summary="Update a banking service",
    ),

    partial_update=extend_schema(
        tags=["Services"],
        summary="Partially update a banking service",
    ),

    destroy=extend_schema(
        tags=["Services"],
        summary="Delete a banking service",
    ),
)
class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer


# ============================================================
# CUSTOMER
# ============================================================

@extend_schema_view(
    list=extend_schema(
        tags=["Customers"],
        summary="List all customers",
    ),

    retrieve=extend_schema(
        tags=["Customers"],
        summary="Get customer by ID",
    ),

    create=extend_schema(
        tags=["Customers"],
        summary="Register a new customer",
    ),

    update=extend_schema(
        tags=["Customers"],
        summary="Update customer information",
    ),

    partial_update=extend_schema(
        tags=["Customers"],
        summary="Partially update customer information",
    ),

    destroy=extend_schema(
        tags=["Customers"],
        summary="Delete a customer",
    ),
)
class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer


# ============================================================
# CUSTOMER LOGIN
# ============================================================

class CustomerLoginView(APIView):

    permission_classes = [AllowAny]

    # Prevent authentication checks before login
    authentication_classes = []

    @extend_schema(
        tags=["Authentication"],
        summary="Customer login",
        description=(
            "Login using customer username and password. "
            "Administrator accounts are not allowed to use this endpoint."
        ),
        request=CustomerLoginSerializer,
        responses={
            200: CustomerLoginResponseSerializer,
        },
    )
    def post(self, request):

        serializer = CustomerLoginSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        customer = serializer.validated_data[
            "customer"
        ]

        token, _ = Token.objects.get_or_create(
            user=customer
        )

        return Response(
            {
                "message": "Login successful.",

                "token": token.key,

                "customer": {
                    "id": customer.id,
                    "first_name": customer.first_name,
                    "last_name": customer.last_name,
                    "username": customer.username,
                    "email": customer.email,
                    "phone": customer.phone,
                },
            },
            status=status.HTTP_200_OK,
        )


# ============================================================
# CUSTOMER LOGOUT
# ============================================================

class CustomerLogoutView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    @extend_schema(
        tags=["Authentication"],
        summary="Customer logout",
        description=(
            "Logout the authenticated customer "
            "and delete the authentication token."
        ),
        request=None,
        responses={
            200: CustomerLogoutResponseSerializer,
        },
    )
    def post(self, request):

        if (
            request.user.is_staff
            or request.user.is_superuser
        ):
            return Response(
                {
                    "detail": (
                        "Administrator accounts cannot "
                        "use customer logout."
                    )
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        try:
            request.user.auth_token.delete()

        except Token.DoesNotExist:
            pass

        return Response(
            {
                "message": "Logout successful."
            },
            status=status.HTTP_200_OK,
        )


class AdminLoginView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    @extend_schema(
        tags=["Authentication"],
        summary="Admin login",
        description=(
            "Login endpoint for staff and superuser accounts only."
        ),
        request=AdminLoginSerializer,
        responses={
            200: AdminLoginResponseSerializer,
        },
    )
    def post(self, request):
        serializer = AdminLoginSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        user = serializer.validated_data["user"]

        token, _ = Token.objects.get_or_create(
            user=user
        )

        return Response(
            {
                "message": "Login successful",
                "token": token.key,
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "first_name": user.first_name,
                    "last_name": user.last_name,
                    "email": user.email,
                    "is_staff": user.is_staff,
                    "is_superuser": user.is_superuser,
                },
            },
            status=status.HTTP_200_OK,
        )



# ============================================================
@extend_schema_view(
    list=extend_schema(
        tags=["ATMs"],
        summary="List all standalone PBZ ATMs",
    ),

    retrieve=extend_schema(
        tags=["ATMs"],
        summary="Get ATM details by ID",
    ),

    create=extend_schema(
        tags=["ATMs"],
        summary="Create a standalone PBZ ATM",
    ),

    update=extend_schema(
        tags=["ATMs"],
        summary="Update a standalone PBZ ATM",
    ),

    partial_update=extend_schema(
        tags=["ATMs"],
        summary="Partially update a standalone PBZ ATM",
    ),

    destroy=extend_schema(
        tags=["ATMs"],
        summary="Delete a standalone PBZ ATM",
    ),
)
class ATMViewSet(viewsets.ModelViewSet):
    queryset = ATM.objects.all()
    serializer_class = ATMSerializer