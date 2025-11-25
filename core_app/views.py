"""
API视图
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.http import JsonResponse
from .models import CityInfo, IDCRoom, HostInfo, PasswordLog, StatRecord
from .serializers import (
    CitySerializer, IDCRoomSerializer, HostSerializer,
    PasswordLogSerializer, StatRecordSerializer
)
import ping3
from typing import Dict, Any


class CityViewSet(viewsets.ModelViewSet):
    """城市信息API"""
    queryset = CityInfo.objects.all()
    serializer_class = CitySerializer


class IDCRoomViewSet(viewsets.ModelViewSet):
    """机房信息API"""
    queryset = IDCRoom.objects.all()
    serializer_class = IDCRoomSerializer


class HostViewSet(viewsets.ModelViewSet):
    """主机信息API"""
    queryset = HostInfo.objects.all()
    serializer_class = HostSerializer

    @action(detail=True, methods=['get'])
    def check_ping(self, request, pk=None) -> Response:
        """
        检测主机Ping可达性

        返回:
            Ping检测结果
        """
        host_obj = self.get_object()

        try:
            ping_time = ping3.ping(host_obj.ip_address, timeout=5)

            if ping_time is not None:
                result_data = {
                    'host_id': host_obj.id,
                    'host_name': host_obj.host_name,
                    'ip_address': host_obj.ip_address,
                    'is_reachable': True,
                    'response_time': round(ping_time * 1000, 2),
                    'message': '主机Ping检测成功'
                }
            else:
                result_data = {
                    'host_id': host_obj.id,
                    'host_name': host_obj.host_name,
                    'ip_address': host_obj.ip_address,
                    'is_reachable': False,
                    'response_time': None,
                    'message': '主机Ping不可达'
                }

            return Response(result_data)

        except Exception as error:
            error_data = {
                'host_id': host_obj.id,
                'host_name': host_obj.host_name,
                'ip_address': host_obj.ip_address,
                'is_reachable': False,
                'response_time': None,
                'message': f'Ping检测失败: {str(error)}'
            }
            return Response(error_data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PasswordLogViewSet(viewsets.ModelViewSet):
    """密码记录API"""
    queryset = PasswordLog.objects.all()
    serializer_class = PasswordLogSerializer


class StatRecordViewSet(viewsets.ModelViewSet):
    """统计记录API"""
    queryset = StatRecord.objects.all()
    serializer_class = StatRecordSerializer


def api_overview(request) -> JsonResponse:
    """
    API概览信息

    返回:
        API基本信息
    """
    overview_data = {
        'api_name': '主机管理系统API',
        'version': '1.0',
        'available_endpoints': {
            'cities': '/api/cities/',
            'idc_rooms': '/api/idc-rooms/',
            'hosts': '/api/hosts/',
            'password_logs': '/api/password-logs/',
            'stat_records': '/api/stat-records/',
        },
        'special_actions': {
            'host_ping_check': '/api/hosts/{id}/check_ping/'
        }
    }
    return JsonResponse(overview_data)