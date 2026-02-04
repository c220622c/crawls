#!./venv/bin/python3.14
"""
海关数据爬取 - SM4解密示例
数据来源: https://online.customs.gov.cn/ociswebserver/
"""

import base64
import requests
from urllib.parse import unquote
from gmssl import sm4


# 固定密钥 (从 menuManger.js 中提取)
SM4_KEY = "1F3uPfGyhj3uSnfW"


def decrypt_sm4(encrypted_str: str, key: str = SM4_KEY) -> str:
    """
    解密海关网站返回的加密数据

    流程: Base64解码 → SM4解密(ECB模式) → UTF-8解码 → URI解码

    Args:
        encrypted_str: 加密的base64字符串
        key: SM4密钥，默认为 '1F3uPfGyhj3uSnfW'

    Returns:
        解密后的明文字符串
    """
    # 1. Base64 解码
    encrypted_bytes = base64.b64decode(encrypted_str)

    # 2. SM4 解密 (ECB模式)
    cipher = sm4.CryptSM4(key, sm4.SM4_DECRYPT)
    decrypted_bytes = cipher.crypt_ecb(encrypted_bytes)

    # 3. 去除padding (SM4使用PKCS7填充)
    padding_len = decrypted_bytes[-1]
    decrypted_bytes = decrypted_bytes[:-padding_len]

    # 4. UTF-8 解码
    try:
        decrypted_str = decrypted_bytes.decode("utf-8")
    except UnicodeDecodeError:
        # 如果UTF-8解码失败，尝试直接解码
        decrypted_str = decrypted_bytes.decode("utf-8", errors="ignore")

    # 5. URI 解码
    result = unquote(decrypted_str)

    return result


def fetch_customs_data(param_code: str, offset: int = 0, limit: int = 10) -> dict:
    """
    爬取海关数据

    Args:
        param_code: 参数代码
            - CusDistrict: 国内地区
            - DomesticPort: 国内口岸
            - OriginCountry: 原产地区
            - Usage: 用途
            - GoodsType: 物品类型
        offset: 页码偏移
        limit: 每页数量

    Returns:
        解密后的JSON数据
    """
    import json

    url = "https://online.customs.gov.cn/ociswebserver/ocis/openParam/queryParamDetailPage"

    params = {"offset": offset, "limit": limit, "paramCode": param_code}

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "application/json",
    }

    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()

    # 返回的数据是加密的base64字符串
    encrypted_data = response.text

    # 解密
    decrypted_json = decrypt_sm4(encrypted_data)

    return json.loads(decrypted_json)


if __name__ == "__main__":

    # 方案1: 使用 gmssl 库
    try:
        data = fetch_customs_data("CusDistrict", offset=0, limit=10)
        print(f"成功获取 {len(data.get('data', []))} 条数据")
        print(f"示例数据: {data.get('data', [])[:2]}")
    except ImportError:
        print("错误: 请先安装 gmssl: pip install gmssl")
    except Exception as e:
        print(f"请求失败: {e}")
