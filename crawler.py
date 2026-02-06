#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import os

# 数据类型配置
DATA_TYPES = {
    "国内地区": "CusDistrict",
    "国内口岸": "CusInlandPortCode",
    "原产地区": "CiqOriginPlace",
    "用途": "CusUsedTo",
    "物品类型": "CusCds8ShipMaterielType",
}

# 输出目录
ENCRYPTED_DIR = "encrypted_files"

BASE_URL = (
    "https://online.customs.gov.cn/ociswebserver/ocis/openParam/queryParamDetailPage"
)


def fetch_data(param_code: str):
    url = f"{BASE_URL}?offset=0&limit=999999&paramCode={param_code}"
    print(f"正在请求: {param_code}")
    response = requests.get(url, timeout=30)
    return response.content


def fetch_all():
    # 确保输出目录存在
    os.makedirs(ENCRYPTED_DIR, exist_ok=True)

    for name, code in DATA_TYPES.items():
        print(f"\n=== {name} ({code}) ===")
        data = fetch_data(code)
        encrypted_str = data.decode("utf-8").strip()

        filename = os.path.join(ENCRYPTED_DIR, f"encrypted_{code}.txt")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(encrypted_str)

        print(f"已保存到: {filename}")
        print(f"密文长度: {len(encrypted_str)}")


if __name__ == "__main__":
    fetch_all()
