"""
核心应用URL配置
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'cities', views.CityViewSet)
router.register(r'idc-rooms', views.IDCRoomViewSet)
router.register(r'hosts', views.HostViewSet)
router.register(r'password-logs', views.PasswordLogViewSet)
router.register(r'stat-records', views.StatRecordViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/overview/', views.api_overview, name='api-overview'),
]