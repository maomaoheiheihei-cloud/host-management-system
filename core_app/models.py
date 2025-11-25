"""
核心数据模型定义
"""

from django.db import models
from django.core.validators import validate_ipv4_address


class CityInfo(models.Model):
    """
    城市信息模型
    """
    city_name = models.CharField(max_length=50, verbose_name="城市名称")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    update_time = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = 'city_info'
        verbose_name = '城市信息'
        verbose_name_plural = verbose_name

    def __str__(self) -> str:
        return self.city_name


class IDCRoom(models.Model):
    """
    机房信息模型
    """
    room_name = models.CharField(max_length=100, verbose_name="机房名称")
    city = models.ForeignKey(CityInfo, on_delete=models.CASCADE, verbose_name="所在城市")
    room_address = models.TextField(verbose_name="机房地址")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        db_table = 'idc_room'
        verbose_name = '机房信息'
        verbose_name_plural = verbose_name

    def __str__(self) -> str:
        return f"{self.room_name} - {self.city.city_name}"


class HostInfo(models.Model):
    """
    主机信息模型
    """
    STATUS_CHOICES = [
        ('running', '运行中'),
        ('stopped', '已停止'),
        ('unknown', '未知'),
    ]

    host_name = models.CharField(max_length=100, verbose_name="主机名称")
    ip_address = models.GenericIPAddressField(
        protocol='IPv4', 
        verbose_name="IP地址",
        validators=[validate_ipv4_address]
    )
    idc_room = models.ForeignKey(IDCRoom, on_delete=models.CASCADE, verbose_name="所属机房")
    root_password = models.CharField(max_length=255, verbose_name="根密码")
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='unknown', 
        verbose_name="主机状态"
    )
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        db_table = 'host_info'
        verbose_name = '主机信息'
        verbose_name_plural = verbose_name

    def __str__(self) -> str:
        return f"{self.host_name} ({self.ip_address})"


class PasswordLog(models.Model):
    """
    密码修改记录模型
    """
    host = models.ForeignKey(HostInfo, on_delete=models.CASCADE, verbose_name="主机")
    old_password = models.CharField(max_length=255, verbose_name="旧密码")
    new_password = models.CharField(max_length=255, verbose_name="新密码")
    change_time = models.DateTimeField(auto_now_add=True, verbose_name="修改时间")

    class Meta:
        db_table = 'pwd_log'
        verbose_name = '密码记录'
        verbose_name_plural = verbose_name

    def __str__(self) -> str:
        return f"{self.host.host_name} - {self.change_time}"


class StatRecord(models.Model):
    """
    统计记录模型
    """
    city = models.ForeignKey(CityInfo, on_delete=models.CASCADE, verbose_name="城市")
    idc_room = models.ForeignKey(IDCRoom, on_delete=models.CASCADE, verbose_name="机房")
    host_count = models.IntegerField(verbose_name="主机数量")
    stat_date = models.DateField(verbose_name="统计日期")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        db_table = 'stat_record'
        verbose_name = '统计记录'
        verbose_name_plural = verbose_name

    def __str__(self) -> str:
        return f"{self.city.city_name}-{self.idc_room.room_name}-{self.stat_date}"