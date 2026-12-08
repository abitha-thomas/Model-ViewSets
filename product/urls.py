from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ProductViewSetview

router = DefaultRouter()
router.register('products' , ProductViewSetview ,basename='product')

urlpatterns = router.urls
