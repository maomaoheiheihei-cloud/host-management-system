"""
Celery定时任务配置
"""

import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'host_system.settings')

app = Celery('host_system')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()