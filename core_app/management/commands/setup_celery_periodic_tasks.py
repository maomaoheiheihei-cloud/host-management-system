"""
设置Celery周期性任务命令
"""

from django.core.management.base import BaseCommand
from django_celery_beat.models import PeriodicTask, IntervalSchedule, CrontabSchedule


class Command(BaseCommand):
    """设置Celery周期性任务"""

    help = '设置Celery周期性任务'

    def handle(self, *args, **options):
        """执行任务设置"""

        # 创建8小时间隔调度
        eight_hour_schedule, _ = IntervalSchedule.objects.get_or_create(
            every=8,
            period=IntervalSchedule.HOURS,
        )

        # 创建每日午夜调度
        midnight_schedule, _ = CrontabSchedule.objects.get_or_create(
            hour=0,
            minute=0,
            day_of_week='*',
            day_of_month='*',
            month_of_year='*',
        )

        # 创建密码修改任务
        PeriodicTask.objects.get_or_create(
            interval=eight_hour_schedule,
            name='修改所有主机密码',
            task='core_app.tasks.change_all_password',
            defaults={'description': '每隔8小时修改所有主机root密码'}
        )

        # 创建每日统计任务
        PeriodicTask.objects.get_or_create(
            crontab=midnight_schedule,
            name='每日主机数量统计',
            task='core_app.tasks.count_daily_host',
            defaults={'description': '每天00:00统计主机数量'}
        )

        self.stdout.write(
            self.style.SUCCESS('Celery周期性任务设置完成')
        )