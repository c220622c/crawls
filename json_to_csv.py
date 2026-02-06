#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import csv
import os
from pathlib import Path


# 数据类型中英文名称映射
DATA_TYPES = {
    "CusDistrict": "国内地区",
    "CusInlandPortCode": "国内口岸",
    "CiqOriginPlace": "原产地区",
    "CusUsedTo": "用途",
    "CusCds8ShipMaterielType": "物品类型",
}

# 输入输出目录配置
JSON_INPUT_DIR = "decrypted_json"
CSV_OUTPUT_DIR = "csv_files"


def _format_header(col_info: dict) -> str:
    """格式化表头：英文名(中文名)"""
    alias = col_info.get('colAlias', '')
    name = col_info.get('colName', '')
    if alias and name:
        return f"{alias}({name})"
    return alias or name


def _get_chinese_name(code: str) -> str:
    """根据英文代码获取中文名称"""
    return DATA_TYPES.get(code, code)


def json_to_csv(json_file: str, csv_file: str | Path | None = None, encoding: str = 'utf-8-sig') -> None:
    """
    将JSON文件转换为CSV文件

    Args:
        json_file: JSON文件路径
        csv_file: CSV文件路径，默认输出到 csv_files/ 目录，文件名用中文
        encoding: CSV文件编码，默认 utf-8-sig (Excel兼容)
    """
    json_path = Path(json_file)
    if not json_path.exists():
        raise FileNotFoundError(f"JSON文件不存在: {json_file}")

    # 读取JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        content = f.read().strip()
        # 处理可能被单引号包裹的情况
        if content.startswith("'") and content.endswith("'"):
            content = content[1:-1]
        data = json.loads(content)

    # 确定输出文件名（使用中文）
    if csv_file is None:
        os.makedirs(CSV_OUTPUT_DIR, exist_ok=True)
        code = json_path.stem  # 去掉.json后缀
        chinese_name = _get_chinese_name(code)
        csv_file = Path(CSV_OUTPUT_DIR) / f"{chinese_name}.csv"
    else:
        csv_file = Path(csv_file)

    # 解析数据结构
    rows, headers = _parse_data(data)

    if not rows:
        print(f"警告: 没有找到数据行")
        return

    # 添加行号列
    headers = ["行号"] + headers
    for i, row in enumerate(rows, 1):
        row["行号"] = i

    # 写入CSV
    with open(csv_file, 'w', encoding=encoding, newline='') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)

    print(f"已转换: {json_file} -> {csv_file}")
    print(f"共 {len(rows)} 行, {len(headers)} 列")


def _parse_data(data):
    """解析JSON数据，返回(行列表, 列名列表, 键名到列名的映射)"""
    headers = []
    rows = []
    key_to_header = {}  # 原始键名 -> 表头列名

    # 格式1: {data: {header: [...], rows: [...]}}
    if isinstance(data, dict) and 'data' in data:
        inner = data['data']
        if isinstance(inner, dict):
            # 提取header定义（合并英文名和中文名）
            if 'header' in inner:
                col_info = inner['header']
                for h in col_info:
                    header_name = _format_header(h)
                    key_name = h.get('colAlias') or h.get('colName')
                    headers.append(header_name)
                    key_to_header[key_name] = header_name
            # 提取rows
            if 'rows' in inner:
                rows = inner['rows']

    # 格式2: 直接是对象数组
    elif isinstance(data, list):
        rows = data
        if rows:
            headers = list(rows[0].keys())
            key_to_header = {k: k for k in headers}

    # 格式3: {rows: [...]} 或直接包含数组的对象
    elif isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, list) and value and isinstance(value[0], dict):
                rows = value
                headers = list(value[0].keys())
                key_to_header = {k: k for k in headers}
                break

    # 确保所有行都有所有列
    normalized_rows = []
    for row in rows:
        normalized = {}
        for key, header in key_to_header.items():
            val = row.get(key, '')
            # 处理嵌套对象
            if isinstance(val, (dict, list)):
                val = json.dumps(val, ensure_ascii=False)
            normalized[header] = val
        normalized_rows.append(normalized)

    return normalized_rows, headers


def batch_convert(pattern: str = '*.json', output_dir: str | None = None) -> None:
    """
    批量转换匹配的JSON文件

    Args:
        pattern: 文件匹配模式，默认从 decrypted_json/ 目录读取 *.json
        output_dir: 输出目录，默认输出到 csv_files/ 目录
    """
    import glob

    # 默认从 decrypted_json/ 目录读取
    if os.path.isabs(pattern):
        files = glob.glob(pattern)
    else:
        files = glob.glob(os.path.join(JSON_INPUT_DIR, pattern))

    if not files:
        print(f"未找到匹配的文件: {pattern}")
        return

    for json_file in files:
        try:
            json_to_csv(json_file)
        except Exception as e:
            print(f"转换失败 {json_file}: {e}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='JSON转CSV工具')
    parser.add_argument('input', nargs='?', help='JSON文件路径')
    parser.add_argument('-o', '--output', help='输出CSV文件路径')
    parser.add_argument('-b', '--batch', action='store_true', help='批量模式')

    args = parser.parse_args()

    if args.batch:
        pattern = args.input or '*.json'
        batch_convert(pattern)
    elif args.input:
        json_to_csv(args.input, args.output)
    else:
        # 默认转换 decrypted_json/ 目录所有JSON
        batch_convert()
