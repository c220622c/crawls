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
解密得到明文json信息，再度处理得到csv文件
