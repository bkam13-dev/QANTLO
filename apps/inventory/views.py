from django.shortcuts import render
from rest_framework import viewsets, permissions
from apps.inventory.models import WareHouse, StockItem, StockMovement
from apps.inventory.models import WareHouse, StockItem, StockMovement
from apps.inventory.serializers import WareHouseSerializer, StockItemSerializer, StockMovementSerializer, DetailStockItemSerializer, DetailStockMovementSerializer
from apps.users.permissions import IsAdmin, IsManager, IsStaff


# Create your views here.



class WareHouseViewset(viewsets.ModelViewSet):
    queryset = WareHouse.objects.all()
    serializer_class = WareHouseSerializer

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
    
    
class StockItemViewset(viewsets.ModelViewSet):
    queryset = StockItem.objects.select_related('product').select_related('warehouse').all()
    
    def get_serializer_class(self):
        if(self.action) not in ['list', 'retrieve']:
            return StockItemSerializer
        return DetailStockItemSerializer
    

    permission_map = {
        "list": IsStaff,
        "retrieve": IsStaff,
        "create": IsStaff,
        "update": IsManager,
        "partial_update": IsManager,
        "destroy": IsAdmin,
    }

    def get_permissions(self):
        permission_class = self.permission_map.get(self.action, IsAdmin)
        return [permissions.IsAuthenticated(), permission_class()]
    
    
    
class StockMovementViewset(viewsets.ModelViewSet):
    queryset = StockMovement.objects.select_related('item__product', 'item__warehouse').select_related('user').all()


    permission_map = {
        "list": IsStaff,
        "retrieve": IsStaff,
        "create": IsStaff,
        "update": IsManager,
        "partial_update": IsManager,
        "destroy": IsAdmin,
    }

    def get_permissions(self):
        permission_class = self.permission_map.get(self.action, IsAdmin)
        return [permissions.IsAuthenticated(), permission_class()]

    
    def get_serializer_class(self):
        if(self.action) not in ['list', 'retrieve']:
            return StockMovementSerializer
        return DetailStockMovementSerializer
    
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
