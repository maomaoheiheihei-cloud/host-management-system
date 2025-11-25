"""
管理后台配置
"""

from django.contrib import admin
from .models import CityInfo, IDCRoom, HostInfo, PasswordLog, StatRecord


@admin.register(CityInfo)
class CityAdmin(admin.ModelAdmin):
    """城市信息管理"""
    list_display = ['id', 'city_name', 'create_time', 'update_time']
    search_fields = ['city_name']
    list_filter = ['create_time']
    ordering = ['-create_time']


@admin.register(IDCRoom)
class IDCRoomAdmin(admin.ModelAdmin):
    """机房信息管理"""
    list_display = ['id', 'room_name', 'city', 'room_address', 'create_time']
    search_fields = ['room_name', 'room_address']
    list_filter = ['city', 'create_time']
    raw_id_fields = ['city']


@admin.register(HostInfo)
class HostAdmin(admin.ModelAdmin):
    """主机信息管理"""
    list_display = ['id', 'host_name', 'ip_address', 'idc_room', 'status', 'create_time']
    search_fields = ['host_name', 'ip_address']
    list_filter = ['status', 'idc_room', 'create_time']
    raw_id_fields = ['idc_room']
    list_editable = ['status']


@admin.register(PasswordLog)
class PwdLogAdmin(admin.ModelAdmin):
    """密码记录管理"""
    list_display = ['id', 'host', 'change_time']
    search_fields = ['host__host_name']
    list_filter = ['change_time']
    readonly_fields = ['change_time']
    raw_id_fields = ['host']


@admin.register(StatRecord)
class StatAdmin(admin.ModelAdmin):
    """统计记录管理"""
    list_display = ['id', 'city', 'idc_room', 'host_count', 'stat_date', 'create_time']
    list_filter = ['stat_date', 'create_time']
    readonly_fields = ['create_time']
    raw_id_fields = ['city', 'idc_room']