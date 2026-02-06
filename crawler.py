#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import os

# 数据类型配置
DATA_TYPES = {
    "包装种类": "CusWrap",
    "包装种类（对应原报关、报检）": "CusMappingPackagekindCode",
    "包装种类（运输工具、舱单）": "SwPackType",
    "币制（货币）": "CusCurr",
    "成交方式": "CusTransac",
    "船舶监管类型": "CusCds8MonitorShipType",
    "船舶种类": "SwCbzldm",
    "地区性质": "CusDistType",
    "港口": "CusPort",
    "港口（对应原报关、报检）": "CusMappingPortCode",
    "港口（运输工具、舱单）": "SwCdsPortCode",
    "关联理由": "CiqCorrelationReason",
    "国别(地区)": "CusCountry",
    "国别(地区)（对应原报关、报检）": "CusMappingCountryCode",
    "国内地区": "CusDistrict",
    "国内口岸": "CusInlandPortCode",
    "海关关区": "CusCustoms",
    "海关税则编号(HS编码)": "CusComplex",
    "货币（币制）（对应原报关、报检）": "CusMappingCurrencyCode",
    "货币（币制）（国标）": "CusMappingCurrencyCode2",
    "货物属性": "CiqGoodsAttr",
    "货物种类（运输工具）": "SwGoodsType",
    "集装箱规格": "CusContaModel",
    "集装箱规格（对应原报关、报检）": "CusMappingNormsCode",
    "集装箱规格型号": "SwContaModel",
    "计量单位": "CusUnit",
    "监管方式": "CusTrade",
    "监管方式（对应原报关、报检）": "CusMappingTradeCode",
    "监管类别名称": "CiqCiqCode2",
    "检验检疫机关": "CiqCusOrganization",
    "检验检疫名称": "CiqCiqCode",
    "结汇方式": "CusLcType",
    "来港目的（运输工具）": "SwShipAim",
    "企业产品许可类别（出口）": "CiqLicenseE",
    "企业产品许可类别（进口）": "CiqLicenseI",
    "企业性质": "CusCoType",
    "申报要素(规格型号)": "CusMerchElement",
    "随附单证（监管证件）": "CusLicensedocu",
    "危包规格": "CiqDangerPackType",
    "物品类型": "CusCds8ShipMaterielType",
    "性别": "SwSex",
    "用途": "CusUsedTo",
    "原产地区": "CiqOriginPlace",
    "运输方式": "CusTransf",
    "运输方式（对应原报关、报检）": "CusMappingTransportCode",
    "运输方式（国标）": "CusCds8ParaTransportType",
    "征减免税方式": "CusLevymode",
    "征免性质": "CusLevytype",
    "证件类型": "SwCertificateType",
    "职务": "SwZwwCbygzwdm",
    "中华人民共和国行政区划": "CusQualAdDivCode",
    "注册食品产品信息编码": "CusCiferHsCiqCodeV",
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
