from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LeadViewSet, CustomerViewSet, InteractionViewSet

# ساخت یک روتر برای مدیریت خودکار آدرس‌ها
router = DefaultRouter()
router.register(r'leads', LeadViewSet)
router.register(r'customers', CustomerViewSet)
router.register(r'interactions', InteractionViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
