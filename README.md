# 海关数据爬取工具

从 [中国海关总署在线服务平台](https://online.customs.gov.cn/) 获取以下领域的基础数据（支持全部 52 种数据类型）：

- 国内地区、国内口岸、原产地区
- 包装种类、币制、成交方式、港口
- 监管方式、运输方式、HS编码、企业性质等

## 功能

- **自动获取密钥**: 每次运行获取最新加密密钥，确保解密成功。
- **全量支持**: 支持海关公开的所有 52 种参数类型。
- **GUI 界面**: 易用的图形界面，支持滚动选择、全选/全不选。
- **缓存清理**: 一键清理中间加密文件及生成的 JSON/CSV 数据。





### GUI 图形界面

```bash
python gui.py
```

运行后弹出图形界面，可选择数据类型并一键执行。

### 命令行

```bash
# 全部执行
python main.py

# 跳过某些步骤
python main.py --skip-crawl    # 仅解密 + 转CSV
python main.py --skip-decrypt  # 仅爬取 + 转CSV
python main.py --skip-csv      # 仅爬取 + 解密
```

## 数据来源

| 数据类型 | paramCode |
|----------|-----------|
| 国内地区 | `CusDistrict` |
| 国内口岸 | `CusInlandPortCode` |
| 原产地区 | `CiqOriginPlace` |
| 用途 | `CusUsedTo` |
| 物品类型 | `CusCds8ShipMaterielType` |

## API 端点

- **数据接口**: `https://online.customs.gov.cn/ociswebserver/ocis/openParam/queryParamDetailPage`
- **加密逻辑**: `https://online.customs.gov.cn/ociswebserver/menuManger`

## 工作原理

1. **爬取**: 从 API 获取 SM4 加密的 base64 数据
2. **解密**: 从 menuManger.js 动态提取密钥，解密得到 JSON
3. **转换**: 将 JSON 转换为 Excel 兼容的 CSV 文件 (UTF-8-BOM)

## 文件说明

```
crawls/
├── gui.py               # GUI 图形界面 (推荐)
├── main.py              # 命令行交互界面
├── crawler.py           # 数据爬取
├── custom_crypto.py     # SM4 解密 + 自动获取密钥
├── decrypt_manager.py   # 批量解密管理
├── json_to_csv.py       # JSON 转 CSV
├── encrypted_files/     # 加密数据存储
├── decrypted_json/      # 解密后 JSON
└── csv_files/           # 最终 CSV 输出
```

## 注意事项

- 服务器密钥可能会不定期更换，工具会自动获取最新密钥


