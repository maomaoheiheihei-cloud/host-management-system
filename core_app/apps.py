from django.apps import AppConfig


class CoreAppConfig(AppConfig):
    """
    核心应用配置
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core_app'
    verbose_name = '核心应用'