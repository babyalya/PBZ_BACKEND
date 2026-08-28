from django.contrib.auth import authenticate
from rest_framework import serializers

from .models import Category, Branch, Service, Customer, ATM


# ============================================================
# CATEGORY
# ============================================================

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


# ============================================================
# BRANCH
# ============================================================

class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = "__all__"


# ============================================================
# SERVICE
# ============================================================

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = "__all__"


# ============================================================
# CUSTOMER
# ============================================================

class CustomerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        min_length=8,
        style={"input_type": "password"},
    )

    class Meta:
        model = Customer

        fields = [
            "id",
            "username",
            "first_name",
            "last_name",
            "email",
            "phone",
            "password",
        ]

        read_only_fields = ["id"]

    def create(self, validated_data):
        password = validated_data.pop("password")

        customer = Customer(
            **validated_data
        )

        customer.set_password(password)
        customer.save()

        return customer

    def update(self, instance, validated_data):
        password = validated_data.pop(
            "password",
            None
        )

        for field, value in validated_data.items():
            setattr(instance, field, value)

        if password:
            instance.set_password(password)

        instance.save()

        return instance


# ============================================================
# CUSTOMER LOGIN
# ============================================================

class CustomerLoginSerializer(serializers.Serializer):
    username = serializers.CharField()

    password = serializers.CharField(
        write_only=True,
        style={"input_type": "password"},
    )

    def validate(self, data):
        username = data.get(
            "username",
            ""
        ).strip()

        password = data.get(
            "password",
            ""
        )

        if not username or not password:
            raise serializers.ValidationError(
                "Username and password are required."
            )

        customer = authenticate(
            username=username,
            password=password,
        )

        if customer is None:
            raise serializers.ValidationError(
                "Incorrect username or password."
            )

        if not customer.is_active:
            raise serializers.ValidationError(
                "Your account has been disabled."
            )

        if customer.is_staff or customer.is_superuser:
            raise serializers.ValidationError(
                "Administrator accounts cannot use customer login."
            )

        data["customer"] = customer

        return data


# ============================================================
# LOGIN RESPONSE
# Used mainly for Swagger documentation
# ============================================================

class CustomerLoginResponseSerializer(serializers.Serializer):
    message = serializers.CharField()
    token = serializers.CharField()
    customer = CustomerSerializer()


# ============================================================
# LOGOUT RESPONSE
# ============================================================

class CustomerLogoutResponseSerializer(serializers.Serializer):
    message = serializers.CharField()



class AdminLoginSerializer(serializers.Serializer):
    username = serializers.CharField()

    password = serializers.CharField(
        write_only=True,
        style={"input_type": "password"},
    )

    def validate(self, data):
        username = data.get("username", "").strip()
        password = data.get("password", "")

        if not username or not password:
            raise serializers.ValidationError(
                "Username and password are required."
            )

        user = authenticate(
            username=username,
            password=password,
        )

        if user is None:
            raise serializers.ValidationError(
                "Incorrect username or password."
            )

        if not user.is_active:
            raise serializers.ValidationError(
                "This account has been disabled."
            )

        if not (user.is_staff or user.is_superuser):
            raise serializers.ValidationError(
                "Administrator access is required."
            )

        data["user"] = user

        return data


class AdminUserSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    username = serializers.CharField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    email = serializers.EmailField()
    is_staff = serializers.BooleanField()
    is_superuser = serializers.BooleanField()


class AdminLoginResponseSerializer(serializers.Serializer):
    message = serializers.CharField()
    token = serializers.CharField()
    user = AdminUserSerializer()




class ATMSerializer(serializers.ModelSerializer):
    class Meta:
        model = ATM

        fields = [
            "id",
            "atm_name",
            "address",
            "latitude",
            "longitude",
            "atm_status",
            "opening_hours",
            "description",
        ]

        read_only_fields = [
            "id"
        ]