"""
自定义异常类
"""

from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from typing import Optional


def custom_exception_handler(exc: Exception, context: dict) -> Optional[Response]:
    """
    自定义异常处理器

    参数:
        exc: 异常对象
        context: 上下文信息

    返回:
        格式化异常响应
    """
    # 调用DRF默认异常处理器
    response = exception_handler(exc, context)

    if response is not None:
        # 自定义错误响应格式
        custom_data = {
            'success': False,
            'error_code': response.status_code,
            'error_message': str(exc),
            'data': None,
            'timestamp': time.time()
        }
        response.data = custom_data

    return response