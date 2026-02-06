#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json
from custom_crypto import decrypt_string

URL = "https://online.customs.gov.cn/ociswebserver/ocis/openParam/queryParamList"

def get_more_params():
    print(f"正在请求参数列表: {URL}")
    try:
        response = requests.get(URL, timeout=30)
        encrypted_data = response.text.strip()
        
        if not encrypted_data:
            print("错误: 返回数据为空")
            return

        print("正在解密数据...")
        decrypted_data = decrypt_string(encrypted_data)
        
        data = json.loads(decrypted_data)
        
        if data.get("ok") and "data" in data:
            param_list = data["data"]
            print(f"\n找到 {len(param_list)} 个参数类型:")
            print("-" * 60)
            print(f"{ '参数名称':<20} | { '参数代码 (paramCode)':<30}")
            print("-" * 60)
            
            for item in param_list:
                name = item.get("paramName", "Unknown")
                code = item.get("paramCode", "Unknown")
                print(f"{name:<20} | {code:<30}")
            
            # 同时也保存到文件方便查看
            with open("all_params.json", "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"\n完整列表已保存到 all_params.json")
            
        else:
            print("解析失败或数据格式不正确")
            print(decrypted_data)

    except Exception as e:
        print(f"发生错误: {e}")

if __name__ == "__main__":
    get_more_params()
