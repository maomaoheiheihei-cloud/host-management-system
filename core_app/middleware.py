"""
自定义中间件
"""

import time
from django.utils.deprecation import MiddlewareMixin
from django.http import HttpRequest, HttpResponse
from typing import Optional, Callable


class RequestTimeMiddleware(MiddlewareMixin):
    """
    请求耗时统计中间件
    """

    def process_request(self, request: HttpRequest) -> None:
        """处理请求开始"""
        request.start_time = time.time()

    def process_response(self, request: HttpRequest, response: HttpResponse) -> HttpResponse:
        """处理请求结束，计算耗时"""
        if hasattr(request, 'start_time'):
            total_time = time.time() - request.start_time
            # 添加耗时到响应头
            response['X-Request-Time'] = f'{total_time:.3f}s'

            # 打印耗时信息到控制台
            time_ms = total_time * 1000
            print(f"请求耗时统计: {request.method} {request.path} - {time_ms:.2f}ms")

        return response