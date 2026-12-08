from django.shortcuts import render
from rest_framework.viewsets import ViewSet , ModelViewSet,ReadOnlyModelViewSet
from . serializers import ProductSerializer
from . models import Product
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated ,AllowAny ,IsAdminUser
from . permission import Mypermissions

class ProductViewSetview(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    authentication_classes=[BasicAuthentication]
    # permission_classes=[IsAuthenticated]
    # permission_classes =[AllowAny]
    # permission_classes=[IsAdminUser]
    permission_classes = [Mypermissions]







# class ProductViewSetview(ReadOnlyModelViewSet):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
