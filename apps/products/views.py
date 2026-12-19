from django.shortcuts import render
from apps.products.models import Product, Category, Supplier, Brand
from apps.products.serializers import ProductSerializer, DetailProductSerializer, TreeCategorySerializer, FlatCategorySerializer, DetailCategorySerializer, SupplierSerializer, BrandSerializer
from rest_framework import viewsets, permissions
from apps.users.permissions import IsAdmin, IsManager, IsStaff

# Create your views here.


class CategoryViewset(viewsets.ModelViewSet):
    queryset = Category.objects.all().prefetch_related("children")


    permission_map = {
        "list": IsStaff,
        "retrieve": IsStaff,
        "create": IsManager,
        "update": IsManager,
        "partial_update": IsManager,
        "destroy": IsAdmin,
    }

    def get_permissions(self):
        permission_class = self.permission_map.get(self.action, IsAdmin)
        return [permissions.IsAuthenticated(), permission_class()]

    def get_serializer_class(self):
        if self.request.query_params.get('tree') == "true":
            return TreeCategorySerializer
        if self.action == 'retrieve':
            return DetailCategorySerializer
        return FlatCategorySerializer  
    

class SupplierViewset(viewsets.ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer

    permission_map = {
        "list": IsStaff,
        "retrieve": IsStaff,
        "create": IsManager,
        "update": IsManager,
        "partial_update": IsManager,
        "destroy": IsAdmin,
    }

    def get_permissions(self):
        permission_class = self.permission_map.get(self.action, IsAdmin)
        return [permissions.IsAuthenticated(), permission_class()]
    
    
class BrandViewset(viewsets.ModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer

    permission_map = {
        "list": IsStaff,
        "retrieve": IsStaff,
        "create": IsManager,
        "update": IsManager,
        "partial_update": IsManager,
        "destroy": IsAdmin,
    }

    def get_permissions(self):
        permission_class = self.permission_map.get(self.action, IsAdmin)
        return [permissions.IsAuthenticated(), permission_class()]
    
    
class ProductViewset(viewsets.ModelViewSet):
    queryset = Product.objects.select_related('category').select_related('supplier').select_related('brand').all()

    permission_map = {
        "list": IsStaff,
        "retrieve": IsStaff,
        "create": IsManager,
        "update": IsManager,
        "partial_update": IsManager,
        "destroy": IsAdmin,
    }

    def get_permissions(self):
        permission_class = self.permission_map.get(self.action, IsAdmin)
        return [permissions.IsAuthenticated(), permission_class()]
    
    def get_serializer_class(self):
        if (self.action) not in ['list', 'retrieve']:
            return ProductSerializer
        return DetailProductSerializer