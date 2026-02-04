"""
海关网站自定义SM4解密实现
基于 https://online.customs.gov.cn/ociswebserver/menuManger?a=7 分析
"""

import base64
import struct
from typing import List


class CustomsSM4:
    """
    海关网站修改版SM4解密

    主要修改点：
    1. 自定义S盒
    2. τ变换后字节重排: [0,1,2,3] -> [0,2,3,1]
    3. 自定义FK参数
    4. 自定义CK参数
    """

    # ===== 修改1: 自定义S盒 =====
    SBOX = [
        0xC7,
        0xD3,
        0x8D,
        0x98,
        0x4D,
        0x1E,
        0x08,
        0x69,
        0x94,
        0x47,
        0xF0,
        0xEC,
        0x4B,
        0x70,
        0x3B,
        0xC4,
        0x12,
        0x7B,
        0x65,
        0xC5,
        0x47,
        0xE4,
        0x92,
        0x38,
        0x1C,
        0xD9,
        0x3B,
        0x7D,
        0x83,
        0xCA,
        0xEA,
        0x18,
        0x6D,
        0x20,
        0x64,
        0xB3,
        0x44,
        0xA6,
        0xD9,
        0xD7,
        0x95,
        0xE0,
        0xFD,
        0x85,
        0xD1,
        0xCA,
        0xE9,
        0xDD,
        0x4F,
        0x79,
        0x58,
        0x1F,
        0xBF,
        0xDD,
        0x54,
        0x7F,
        0x64,
        0xC8,
        0xC8,
        0x51,
        0xA8,
        0x72,
        0x7D,
        0x09,
        0x4A,
        0x13,
        0xB4,
        0x41,
        0x51,
        0xC7,
        0xA1,
        0x83,
        0x35,
        0x14,
        0x3E,
        0x59,
        0x48,
        0xE8,
        0x58,
        0xE7,
        0x80,
        0x09,
        0xC9,
        0x3E,
        0x81,
        0xBE,
        0x16,
        0xD2,
        0xC8,
        0x4E,
        0x5A,
        0x36,
        0x64,
        0xF2,
        0x91,
        0xB8,
        0xC3,
        0x58,
        0x72,
        0x2B,
        0x69,
        0x93,
        0x3F,
        0x5B,
        0x9E,
        0x0E,
        0xB2,
        0x04,
        0xA6,
        0x89,
        0xDA,
        0xAB,
        0x0D,
        0xA4,
        0xCA,
        0x1B,
        0xDF,
        0xC7,
        0x9C,
        0xC2,
        0xB7,
        0xB1,
        0xF7,
        0x8B,
        0x74,
        0x88,
        0x5C,
        0xCC,
        0xBB,
        0x39,
        0x1B,
        0xC7,
        0x28,
        0x2E,
        0xDB,
        0x6A,
        0x80,
        0x7A,
        0xBF,
        0xAE,
        0xE6,
        0x3B,
        0xC2,
        0x01,
        0xC1,
        0x74,
        0x93,
        0xA2,
        0x37,
        0xB4,
        0xA6,
        0x49,
        0x66,
        0x79,
        0x6D,
        0x24,
        0xBE,
        0xEF,
        0xBE,
        0x93,
        0x95,
        0xED,
        0x21,
        0x40,
        0x0A,
        0x56,
        0x9C,
        0x8F,
        0x89,
        0xD9,
        0x9E,
        0x1A,
        0x72,
        0xB2,
        0xB0,
        0x89,
        0x54,
        0x91,
        0x2B,
        0xDE,
        0xE4,
        0x8A,
        0xBA,
        0xB4,
        0x9A,
        0xDE,
        0x60,
        0x2C,
        0xC1,
        0x14,
        0x14,
        0x28,
        0x90,
        0x5C,
        0x08,
        0xD4,
        0x62,
        0xD8,
        0x95,
        0x51,
        0xC9,
        0xA2,
        0x72,
        0x47,
        0xF0,
        0xB2,
        0xB6,
        0x34,
        0x31,
        0xE0,
        0x2C,
        0x53,
        0x3F,
        0xA8,
        0xC5,
        0xE5,
        0x36,
        0xEF,
        0x34,
        0xF4,
        0x21,
        0x7E,
        0xDE,
        0xC4,
        0x54,
        0x3E,
        0x6A,
        0xC2,
        0x73,
        0xAC,
        0xB5,
        0xCE,
        0x19,
        0xE7,
        0xDD,
        0xA7,
        0x63,
        0x96,
        0x4A,
        0x97,
        0xB2,
        0xAA,
        0x04,
        0xB6,
        0xC2,
        0x50,
        0xC0,
        0x29,
        0x04,
        0xBC,
        0x33,
        0x0F,
        0x2B,
        0x58,
        0xEF,
        0xDD,
    ]

    # ===== 修改3: 自定义FK参数 =====
    FK = [0x57C4FF78, 0xA8F18AE4, 0xD2F1FCE5, 0x340BE533]

    # ===== 修改4: 自定义CK参数 =====
    CK = [
        0x163F29F8,
        0x62874935,
        0x55A4EE2B,
        0x537F6BB0,
        0x5CECE99D,
        0x962392C5,
        0x229E1FEF,
        0x1C70EF8B,
        0x7E9F2781,
        0xDFDAF135,
        0xF568E731,
        0xEA1EA917,
        0x007FF9BC,
        0x4DC8FA2F,
        0xAA5EF1EF,
        0x7FF1F8E3,
        0x2A82C33E,
        0xECD901F2,
        0x41246414,
        0xC3B093C0,
        0x0B8D080E,
        0x2B5A94BD,
        0xF27C6F7A,
        0xD22B0F36,
        0x2E45D880,
        0x5A6C5D80,
        0xEA1CB4D7,
        0x16F446FB,
        0x1542E32B,
        0x878E50E1,
        0xBD45321E,
        0xF5EA4603,
    ]

    def __init__(self, key: str):
        """初始化SM4，密钥需要16字节"""
        self.sk = self._key_expansion(key.encode())

    def _sbox(self, x: int) -> int:
        """S盒替换"""
        return self.SBOX[x]

    def _tau(self, x: int) -> int:
        """
        非线性变换τ（含修改2的字节重排）

        标准SM4: [S(a0), S(a1), S(a2), S(a3)]
        海关JS:  [S(a0), S(a1), S(a2), S(a3)] → [S(a0), S(a2), S(a3), S(a1)]  ← 重排!
                即: [0,1,2,3] -> [0,3,1,2]
        """
        a = [0] * 4
        a[0] = (x >> 24) & 0xFF
        a[1] = (x >> 16) & 0xFF
        a[2] = (x >> 8) & 0xFF
        a[3] = x & 0xFF

        # S盒替换 + 字节重排 [0,1,2,3] -> [0,3,1,2]
        b0 = self._sbox(a[0])
        b1 = self._sbox(a[1])  # 注意：这个值最终放到位置3
        b2 = self._sbox(a[2])  # 注意：这个值最终放到位置1
        b3 = self._sbox(a[3])  # 注意：这个值最终放到位置2

        # 输出顺序: b0在位置0, b1在位置3, b2在位置1, b3在位置2
        return (b0 << 24) | (b2 << 16) | (b3 << 8) | b1

    def _tau_standard(self, x: int) -> int:
        """
        标准非线性变换τ（用于密钥扩展，不重排）

        标准SM4: [S(a0), S(a1), S(a2), S(a3)]
        """
        a = [0] * 4
        a[0] = (x >> 24) & 0xFF
        a[1] = (x >> 16) & 0xFF
        a[2] = (x >> 8) & 0xFF
        a[3] = x & 0xFF

        # 标准S盒替换，不重排
        return (self._sbox(a[0]) << 24) | (self._sbox(a[1]) << 16) | (self._sbox(a[2]) << 8) | self._sbox(a[3])

    def _l(self, x: int) -> int:
        """线性变换L（标准）"""
        return (
            x
            ^ self._rotl(x, 2)
            ^ self._rotl(x, 10)
            ^ self._rotl(x, 18)
            ^ self._rotl(x, 24)
        )

    def _l_prime(self, x: int) -> int:
        """密钥扩展用的线性变换L'（标准）"""
        return x ^ self._rotl(x, 13) ^ self._rotl(x, 23)

    def _t(self, x: int) -> int:
        """T变换 = L(τ(x))"""
        return self._l(self._tau(x))

    def _t_prime(self, x: int) -> int:
        """密钥扩展用的T'变换 = L'(τ_standard(x))"""
        return self._l_prime(self._tau_standard(x))

    @staticmethod
    def _rotl(x: int, n: int) -> int:
        """循环左移"""
        x &= 0xFFFFFFFF
        return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF

    def _key_expansion(self, key: bytes) -> List[int]:
        """
        密钥扩展，生成32个轮密钥
        """
        if len(key) != 16:
            raise ValueError("密钥必须是16字节")

        # 将16字节密钥转换为4个32位字，与FK异或
        k = [0] * 36
        k[0] = struct.unpack(">I", key[0:4])[0] ^ self.FK[0]
        k[1] = struct.unpack(">I", key[4:8])[0] ^ self.FK[1]
        k[2] = struct.unpack(">I", key[8:12])[0] ^ self.FK[2]
        k[3] = struct.unpack(">I", key[12:16])[0] ^ self.FK[3]

        # 生成32个轮密钥
        for i in range(32):
            k[i + 4] = k[i] ^ self._t_prime(k[i + 1] ^ k[i + 2] ^ k[i + 3] ^ self.CK[i])

        return k[4:36]

    def _sm4_one_block(self, ciphertext: bytes) -> bytes:
        """解密一个16字节块"""
        x = [0] * 36

        # 输入：大端序读取4个32位字
        x[0] = struct.unpack(">I", ciphertext[0:4])[0]
        x[1] = struct.unpack(">I", ciphertext[4:8])[0]
        x[2] = struct.unpack(">I", ciphertext[8:12])[0]
        x[3] = struct.unpack(">I", ciphertext[12:16])[0]

        # 32轮迭代（解密时轮密钥逆序使用）
        for i in range(32):
            x[i + 4] = x[i] ^ self._t(x[i + 1] ^ x[i + 2] ^ x[i + 3] ^ self.sk[31 - i])

        # 反序输出（Feistel结构特点）
        result = struct.pack(">IIII", x[35], x[34], x[33], x[32])
        return result

    def decrypt(self, ciphertext: bytes, unpad: bool = True) -> bytes:
        """
        解密（ECB模式）

        Args:
            ciphertext: 密文字节
            unpad: 是否去除PKCS7填充

        Returns:
            明文字节
        """
        if len(ciphertext) % 16 != 0:
            raise ValueError("密文长度必须是16的倍数")

        plaintext = b""
        for i in range(0, len(ciphertext), 16):
            plaintext += self._sm4_one_block(ciphertext[i : i + 16])

        # 去除PKCS7填充
        if unpad and plaintext:
            pad_len = plaintext[-1]
            if 1 <= pad_len <= 16:
                plaintext = plaintext[:-pad_len]

        return plaintext


def MuData_KXC(ciphertext_b64: str, key: str = "1F3uPfGyhj3uSnfW") -> str:
    """
    对应网页中的MuData_KXC函数

    Args:
        ciphertext_b64: Base64编码的密文
        key: 解密密钥，默认为网页硬编码的密钥

    Returns:
        解密后的UTF-8字符串
    """
    try:
        # Base64解码
        ciphertext = base64.b64decode(ciphertext_b64)

        # SM4解密
        sm4 = CustomsSM4(key)
        plaintext = sm4.decrypt(ciphertext)

        # UTF-8解码
        return plaintext.decode("utf-8")
    except Exception as e:
        return f"解密失败: {e}"


if __name__ == "__main__":
    # 使用示例
    encrypted = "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"  # 替换为实际的Base64密文
    if encrypted:
        result = MuData_KXC(encrypted)
        print(f"解密结果: {result}")
    else:
        print("请提供加密数据进行测试")
