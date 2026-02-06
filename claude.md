# 海关数据解密 - 进度记录

## 问题
- API返回的base64数据使用SM4算法加密
- 密钥: `1F3uPfGyhj3uSnfW`
- 已知网站能正确解密，但Python实现结果不正确

## 文件
- `crawler.py` - 爬虫，获取加密数据
- `Mu64.js` - base64解码库
- `menuManger.js` - SM4解密代码（有反调试，Node.js无法运行）
- `sm4_core.js` - 简化版SM4代码（解密结果不正确）
- `encrypted_*.txt` - 加密数据文件
- `decrypt_tool.html` - HTML解密工具（依赖网站环境）

## 当前状态
- ✅ 网站JS解密正常
- ✅ `decrypt_tool.html` 可用（需先打开海关网站页面）
- ❌ Python sm4_decrypt.py 解密结果错误
- ❌ 纯Python解密实现待完成

## 使用方法
1. 打开 https://online.customs.gov.cn/ 加载页面
2. 在同一浏览器打开 `decrypt_tool.html`
3. 选择加密文件点击解密
4. 下载JSON结果
