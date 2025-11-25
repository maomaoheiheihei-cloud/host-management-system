"""
API序列化器
"""

from rest_framework import serializers
from .models import CityInfo, IDCRoom, HostInfo, PasswordLog, StatRecord


class CitySerializer(serializers.ModelSerializer):
    """城市信息序列化器"""

    class Meta:
        model = CityInfo
        fields = ['id', 'city_name', 'create_time', 'update_time']


class IDCRoomSerializer(serializers.ModelSerializer):
    """机房信息序列化器"""
    city_name = serializers.CharField(source='city.city_name', read_only=True)

    class Meta:
        model = IDCRoom
        fields = ['id', 'room_name', 'city', 'city_name', 'room_address', 'create_time']


class HostSerializer(serializers.ModelSerializer):
    """主机信息序列化器"""
    idc_room_name = serializers.CharField(source='idc_room.room_name', read_only=True)
    city_name = serializers.CharField(source='idc_room.city.city_name', read_only=True)

    class Meta:
        model = HostInfo
        fields = [
            'id', 'host_name', 'ip_address', 'idc_room', 'idc_room_name',
            'city_name', 'root_password', 'status', 'create_time'
        ]
        extra_kwargs = {
            'root_password': {'write_only': True}
        }


class PasswordLogSerializer(serializers.ModelSerializer):
    """密码记录序列化器"""
    host_name = serializers.CharField(source='host.host_name', read_only=True)

    class Meta:
        model = PasswordLog
        fields = ['id', 'host', 'host_name', 'old_password', 'new_password', 'change_time']


class StatRecordSerializer(serializers.ModelSerializer):
    """统计记录序列化器"""
    city_name = serializers.CharField(source='city.city_name', read_only=True)
    room_name = serializers.CharField(source='idc_room.room_name', read_only=True)

    class Meta:
        model = StatRecord
        fields = ['id', 'city', 'city_name', 'idc_room', 'room_name', 'host_count', 'stat_date', 'create_time']