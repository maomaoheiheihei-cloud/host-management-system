"""
定时任务定义
"""

from celery import shared_task
from django.utils import timezone
from datetime import datetime, timedelta
import random
import string
from .models import HostInfo, PasswordLog, CityInfo, IDCRoom, StatRecord
from .utils import get_password_tool


@shared_task
def change_all_password():
    """
    修改所有主机root密码任务
    每隔8小时执行一次
    """
    password_tool = get_password_tool()
    updated_count = 0

    try:
        all_hosts = HostInfo.objects.all()

        for single_host in all_hosts:
            # 生成新随机密码（8位字母数字组合）
            new_password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))

            # 加密新密码
            encrypted_new_password = password_tool.encrypt_password(new_password)

            # 创建密码修改记录
            PasswordLog.objects.create(
                host=single_host,
                old_password=single_host.root_password,
                new_password=encrypted_new_password
            )

            # 更新主机密码
            single_host.root_password = encrypted_new_password
            single_host.save()

            updated_count += 1

        return f"密码修改任务完成：成功更新{updated_count}台主机密码"

    except Exception as error:
        return f"密码修改任务失败：{str(error)}"


@shared_task
def count_daily_host():
    """
    每日主机数量统计任务
    每天00:00执行
    """
    try:
        # 获取统计日期（前一天）
        stat_date = timezone.now().date()

        # 获取所有城市和机房组合
        all_cities = CityInfo.objects.all()
        stat_count = 0

        for single_city in all_cities:
            # 获取该城市的所有机房
            city_rooms = IDCRoom.objects.filter(city=single_city)

            for single_room in city_rooms:
                # 统计该机房的主机数量
                host_count = HostInfo.objects.filter(idc_room=single_room).count()

                # 创建统计记录
                StatRecord.objects.create(
                    city=single_city,
                    idc_room=single_room,
                    host_count=host_count,
                    stat_date=stat_date
                )

                stat_count += 1

        return f"每日统计任务完成：生成{stat_count}条统计记录"

    except Exception as error:
        return f"每日统计任务失败：{str(error)}"


@shared_task
def test_celery_working():
    """
    Celery任务测试函数
    """
    current_time = timezone.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"Celery任务测试成功 - 当前时间：{current_time}"