> [!NOTE] 获取以下领域的海关通关信息
* 国内地区
* 国内口岸 
* 原产地区 
* 用途 
* 物品类型
> [!NOTE] from
[[https://online.customs.gov.cn/ociswebserver/pages/cus/#/tgcs/info]]

Request URL:[[https://online.customs.gov.cn/ociswebserver/ocis/openParam/queryParamDetailPage?offset=0&limit=10&paramCode=xxxxxx]]
offset: if reject will return null
limit可以调为999999
| type | paramCode |
|-------------- | --------------- |
| 国内地区|CusDistrict|
| 国内口岸 |CusInlandPortCode|
| 原产地区 |CiqOriginPlace|
| 用途 |CusUsedTo|
| 物品类型|CusCds8ShipMaterielType|
返回密文,通过:
> [!CITE]function loadAESDecryptStr(str) {
    var result = MuData_KXC(str, '1F3uPfGyhj3uSnfW');
    return result;
 }
解密得到：
```json
{
  "ok": true,
  "data": {
    "count": 42,
    "header": [
      {
        "colAlias": "materielTypeCode",
        "colName": "物品类型代码"
      },
      {
        "colAlias": "materielTypeName",
        "colName": "物品类型名称"
      }
    ],
    "rows": [
      {
        "materielTypeName": "其它",
        "materielTypeCode": "0100",
        "rn": 1
      },
      {
        "materielTypeName": "保税燃料油(重油)",
        "materielTypeCode": "0201",
        "rn": 2
      },
      {
        "materielTypeName": "保税轻柴油(轻油)",
        "materielTypeCode": "0202",
        "rn": 3
      },
      {
        "materielTypeName": "保税润滑油",
        "materielTypeCode": "0203",
        "rn": 4
      },
      {
        "materielTypeName": "保税油漆",
        "materielTypeCode": "0204",
        "rn": 5
      },
      {
        "materielTypeName": "保税船用备件",
        "materielTypeCode": "0205",
        "rn": 6
      },
      {
        "materielTypeName": "保税船用料件",
        "materielTypeCode": "0206",
        "rn": 7
      },
      {
        "materielTypeName": "跨关区保税燃料油直供",
        "materielTypeCode": "0211",
        "rn": 8
      },
      {
        "materielTypeName": "跨关区保税轻柴油直供",
        "materielTypeCode": "0212",
        "rn": 9
      },
      {
        "materielTypeName": "其他燃料油",
        "materielTypeCode": "0299",
        "rn": 10
      }
    ]
  }
}

```
