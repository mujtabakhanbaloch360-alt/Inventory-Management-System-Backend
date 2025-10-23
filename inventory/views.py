from rest_framework import viewsets
from rest_framework.authtoken.models import Token
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import authenticate, get_user_model
from .models import Seller, Item, Purchase, Sale
from .serializers import SellerSerializer, ItemSerializer, PurchaseSerializer, SaleSerializer
from .models import Category
from .serializers import CategorySerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

User = get_user_model()


# ✅ Custom login with email
class CustomAuthTokenByEmail(APIView):
    def post(self, request, *args, **kwargs):
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response({"error": "Email and password required"}, status=400)

        try:
            user_obj = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "Invalid credentials"}, status=401)

        user = authenticate(username=user_obj.username, password=password)

        if user is not None:
            token, _ = Token.objects.get_or_create(user=user)
            return Response({
                "token": token.key,
                "user_id": user.pk,
                "email": user.email,
                "role": user.role,  # ✅ role from custom user model
            })

        return Response({"error": "Invalid credentials"}, status=401)

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

# ✅ CRUD ViewSets
class SellerViewSet(viewsets.ModelViewSet):
    queryset = Seller.objects.all()
    serializer_class = SellerSerializer


class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer


class PurchaseViewSet(viewsets.ModelViewSet):
    queryset = Purchase.objects.all()
    serializer_class = PurchaseSerializer


class SaleViewSet(viewsets.ModelViewSet):
    queryset = Sale.objects.all()
    serializer_class = SaleSerializer
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def stats_view(request):
    total_categories = Category.objects.count()
    total_items = Item.objects.count()
    total_sellers = Seller.objects.count()
    total_purchases = Purchase.objects.count()
    total_sales = Sale.objects.count()

    return Response({
        "total_categories": total_categories,
        "total_items": total_items,
        "total_sellers": total_sellers,
        "total_purchases": total_purchases,
        "total_sales": total_sales,
    })