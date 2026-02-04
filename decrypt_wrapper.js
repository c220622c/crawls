/**
 * 解密包装器 - 用于Node.js调用menuManger.js中的解密函数
 */

// 模拟window对象
global.window = global;

// 加载base64js库
const base64js = require('./Mu64.js');
global.base64js = base64js;

// 加载menuManger.js
require('./menuManger.js');

// 导出解密函数
module.exports = {
    loadAESDecryptStr: (str) => {
        try {
            const result = global.MuData_KXC(str, '1F3uPfGyhj3uSnfW');
            return result;
        } catch (e) {
            console.error('解密失败:', e.message);
            return null;
        }
    }
};
