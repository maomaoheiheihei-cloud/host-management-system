"""
基础工具类
"""

import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import os
from typing import Optional
import logging

# 配置日志
logger = logging.getLogger(__name__)


class PasswordTool:
    """密码加密工具类"""

    def __init__(self) -> None:
        # 生成固定密钥（生产环境应从安全配置读取）
        self._secret_key = Fernet.generate_key()
        self._cipher_suite = Fernet(self._secret_key)
        logger.info("密码工具初始化完成")

    def encrypt_password(self, plain_password: str) -> str:
        """加密密码"""
        try:
            encrypted_bytes = self._cipher_suite.encrypt(plain_password.encode())
            encrypted_text = encrypted_bytes.decode()
            logger.debug("密码加密成功")
            return encrypted_text
        except Exception as error:
            logger.error(f"密码加密失败: {error}")
            raise ValueError(f"密码加密失败: {error}")

    def decrypt_password(self, encrypted_password: str) -> str:
        """解密密码"""
        try:
            decrypted_bytes = self._cipher_suite.decrypt(encrypted_password.encode())
            decrypted_text = decrypted_bytes.decode()
            logger.debug("密码解密成功")
            return decrypted_text
        except Exception as error:
            logger.error(f"密码解密失败: {error}")
            raise ValueError(f"密码解密失败: {error}")


def get_password_tool() -> PasswordTool:
    """
    获取密码工具实例

    返回:
        PasswordTool实例
    """
    return PasswordTool()
