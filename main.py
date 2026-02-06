#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse


def main():
    parser = argparse.ArgumentParser(description="海关数据爬取工具")
    parser.add_argument(
        "--skip-crawl", action="store_true", help="跳过爬取，使用已有加密文件"
    )
    parser.add_argument(
        "--skip-decrypt", action="store_true", help="跳过解密，使用已有JSON文件"
    )
    parser.add_argument("--skip-csv", action="store_true", help="跳过CSV转换")

    args = parser.parse_args()

    # 1. 爬取
    if not args.skip_crawl:
        print("=" * 50)
        print("爬取加密数据")
        print("=" * 50)
        import crawler

        crawler.fetch_all()
        print()

    # 2. 解密
    if not args.skip_decrypt:
        print("=" * 50)
        print("解密数据")
        print("=" * 50)
        import decrypt_manager

        decrypt_manager.decrypt_all_files()
        print()

    # 3. 转换CSV
    if not args.skip_csv:
        print("=" * 50)
        print("转换CSV")
        print("=" * 50)
        import json_to_csv

        json_to_csv.batch_convert()

    print("\n" + "=" * 50)
    print("完成")
    print("=" * 50)


if __name__ == "__main__":
    main()
