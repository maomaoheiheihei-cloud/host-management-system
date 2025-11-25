"""
初始化系统数据命令
"""

from django.core.management.base import BaseCommand
from core_app.models import CityInfo, IDCRoom, HostInfo
from core_app.utils import get_password_tool


class Command(BaseCommand):
    """初始化系统测试数据"""

    help = '初始化系统测试数据'

    def handle(self, *args, **options):
        """执行数据初始化"""

        password_tool = get_password_tool()

        # 创建测试城市
        test_cities = ['北京', '上海', '深圳']
        for city_name in test_cities:
            CityInfo.objects.get_or_create(city_name=city_name)

        self.stdout.write(self.style.SUCCESS('城市数据初始化完成'))

        # 创建测试机房
        beijing_city = CityInfo.objects.get(city_name='北京')
        IDCRoom.objects.get_or_create(
            room_name='北京测试机房',
            city=beijing_city,
            defaults={'room_address': '北京市海淀区测试地址'}
        )

        self.stdout.write(self.style.SUCCESS('机房数据初始化完成'))

        # 创建测试主机
        test_room = IDCRoom.objects.get(room_name='北京测试机房')
        test_hosts = [
            {'name': 'web-server-01', 'ip': '192.168.1.100'},
            {'name': 'db-server-01', 'ip': '192.168.1.101'},
        ]

        for host_info in test_hosts:
            HostInfo.objects.get_or_create(
                host_name=host_info['name'],
                ip_address=host_info['ip'],
                idc_room=test_room,
                defaults={
                    'root_password': password_tool.encrypt_password('initial123'),
                    'status': 'running'
                }
            )

        self.stdout.write(self.style.SUCCESS('主机数据初始化完成'))
        self.stdout.write(self.style.SUCCESS('系统数据初始化全部完成'))