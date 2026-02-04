#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
海关通关信息爬虫
支持爬取：国内地区、国内口岸、原产地区、用途、物品类型
"""

# import os
# import json
# import subprocess
import requests


# 数据类型配置
DATA_TYPES = {
    "国内地区": "CusDistrict",
    "国内口岸": "CusInlandPortCode",
    "原产地区": "CiqOriginPlace",
    "用途": "CusUsedTo",
    "物品类型": "CusCds8ShipMaterielType",
}

BASE_URL = (
    "https://online.customs.gov.cn/ociswebserver/ocis/openParam/queryParamDetailPage"
)


def fetch_data(param_code: str) -> dict | None:
    """获取指定类型的数据"""
    url = f"{BASE_URL}?offset=0&limit=999999&paramCode={param_code}"
    print(f"正在请求: {param_code}")

    response = requests.get(url, timeout=30)
    response.raise_for_status()


def main():
    """主函数 - 爬取所有类型"""
    all_data = {}

    for name, code in DATA_TYPES.items():
        data = fetch_data(code)
        if data:
            all_data[name] = data

    # 返回数据供后续处理
    return all_data


if __name__ == "__main__":
    result = main()
    print(f"\n爬取完成，共获取 {len(result)} 类数据")
    print(result)
