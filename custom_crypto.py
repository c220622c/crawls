import struct
import requests
import re

# Auto-fetch key from server
MENUMANAGER_URL = "https://online.customs.gov.cn/ociswebserver/menuManger"

_cached_key = None


def get_latest_key():
    """从线上 menuManger.js 获取最新密钥"""
    global _cached_key

    if _cached_key:
        return _cached_key

    try:
        resp = requests.get(MENUMANAGER_URL, timeout=10)
        # 匹配 MuData_KXC(str, 'KEY') 模式
        match = re.search(r"MuData_KXC\(\w+,\s*['\"]([A-Za-z0-9]+)['\"]\)", resp.text)
        if match:
            _cached_key = match.group(1)
            print(f"[INFO] 从服务器获取最新密钥: {_cached_key}")
            return _cached_key
        else:
            print("[WARN] 未能从服务器获取密钥，使用默认密钥")
            return "ZinuVXjIq9IduE3s"
    except Exception as e:
        print(f"[ERROR] 获取密钥失败: {e}，使用默认密钥")
        return "ZinuVXjIq9IduE3s"


# Custom SM4 Constants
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
    0x07FF9BC,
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

FK = [0x57C4FF78, 0xA8F18AE4, 0xD2F1FCE5, 0x340BE533]


def to_int32(x):
    """Convert a Python integer to a 32-bit signed integer (like JS)."""
    x = x & 0xFFFFFFFF
    if x & 0x80000000:
        return x - 0x100000000
    return x


def rotl(x, n):
    """JS-like bitwise rotation (using signed right shift)."""
    x = to_int32(x)
    # JS: (x << n) | (x >> (32 - n))
    res = (x << n) | (x >> (32 - n))
    return res & 0xFFFFFFFF


def non_linear_transform_custom(x):
    """Custom non-linear transform matching the round function in JS."""
    # Bytes are extracted using signed shift in JS, but masked with 0xFF
    b0 = (to_int32(x) >> 24) & 0xFF
    b1 = (to_int32(x) >> 16) & 0xFF
    b2 = (to_int32(x) >> 8) & 0xFF
    b3 = to_int32(x) & 0xFF

    sb0 = SBOX[b0]
    sb1 = SBOX[b1]
    sb2 = SBOX[b2]
    sb3 = SBOX[b3]

    # JS: (res[0]<<24)|(res[1]<<16)|(res[2]<<8)|res[3]
    # where res = [S(b0), S(b2), S(b3), S(b1)]
    res0 = to_int32(sb0 << 24)
    res1 = to_int32(sb2 << 16)
    res2 = to_int32(sb3 << 8)
    res3 = to_int32(sb1)

    return (res0 | res1 | res2 | res3) & 0xFFFFFFFF


def non_linear_transform_standard(x):
    """Standard SM4 non-linear transform (S-Box each byte)."""
    b0 = (to_int32(x) >> 24) & 0xFF
    b1 = (to_int32(x) >> 16) & 0xFF
    b2 = (to_int32(x) >> 8) & 0xFF
    b3 = to_int32(x) & 0xFF

    sb0 = SBOX[b0]
    sb1 = SBOX[b1]
    sb2 = SBOX[b2]
    sb3 = SBOX[b3]

    res0 = to_int32(sb0 << 24)
    res1 = to_int32(sb1 << 16)
    res2 = to_int32(sb2 << 8)
    res3 = to_int32(sb3)

    return (res0 | res1 | res2 | res3) & 0xFFFFFFFF


def linear_transform_key(x):
    # JS: x ^ rotl(x, 13) ^ rotl(x, 23)
    # All ^ and results in JS are 32-bit signed
    x = to_int32(x)
    r1 = to_int32(rotl(x, 13))
    r2 = to_int32(rotl(x, 23))
    return (x ^ r1 ^ r2) & 0xFFFFFFFF


def linear_transform(x):
    # JS: x ^ rotl(x, 2) ^ rotl(x, 10) ^ rotl(x, 18) ^ rotl(x, 24)
    x = to_int32(x)
    r1 = to_int32(rotl(x, 2))
    r2 = to_int32(rotl(x, 10))
    r3 = to_int32(rotl(x, 18))
    r4 = to_int32(rotl(x, 24))
    return (x ^ r1 ^ r2 ^ r3 ^ r4) & 0xFFFFFFFF


def sm4_key_schedule(key_bytes):
    # JS bytesToUint32 returns signed 32-bit
    def bytes_to_u32_js(b, off):
        res = (b[off] << 24) | (b[off + 1] << 16) | (b[off + 2] << 8) | b[off + 3]
        return to_int32(res)

    k = [0] * 36
    k[0] = bytes_to_u32_js(key_bytes, 0) ^ to_int32(FK[0])
    k[1] = bytes_to_u32_js(key_bytes, 4) ^ to_int32(FK[1])
    k[2] = bytes_to_u32_js(key_bytes, 8) ^ to_int32(FK[2])
    k[3] = bytes_to_u32_js(key_bytes, 12) ^ to_int32(FK[3])
    # Apply mask after XOR to stay in 32-bit range
    for i in range(4):
        k[i] = to_int32(k[i])

    rk_list = []
    for i in range(32):
        x = to_int32(k[i + 1] ^ k[i + 2] ^ k[i + 3] ^ CK[i])
        t = non_linear_transform_standard(x)
        rk = to_int32(k[i] ^ linear_transform_key(t))
        k[i + 4] = rk
        rk_list.append(rk)

    return rk_list


def sm4_one_round(sk, block_bytes):
    def bytes_to_u32_js(b, off):
        res = (b[off] << 24) | (b[off + 1] << 16) | (b[off + 2] << 8) | b[off + 3]
        return to_int32(res)

    state = [
        bytes_to_u32_js(block_bytes, 0),
        bytes_to_u32_js(block_bytes, 4),
        bytes_to_u32_js(block_bytes, 8),
        bytes_to_u32_js(block_bytes, 12),
    ]

    for i in range(32):
        # JS: w0 ^ T(w1^w2^w3^ki)
        mid = to_int32(state[1] ^ state[2] ^ state[3] ^ sk[i])
        t = non_linear_transform_custom(mid)
        l_t = linear_transform(t)
        new_word = to_int32(state[0] ^ l_t)

        state.append(new_word)
        state.pop(0)

    # Result: [X35, X34, X33, X32]
    # In state: [X32, X33, X34, X35]
    res_words = [state[3], state[2], state[1], state[0]]

    output = bytearray()
    for w in res_words:
        # standard 4-byte big-endian
        output.extend(struct.pack(">i", w))  # Using 'i' for signed 32-bit
    return output


def decrypt_bytes(ciphertext_bytes, key_bytes):
    if len(key_bytes) != 16:
        raise ValueError("Key must be 16 bytes")

    # Generate round keys
    round_keys = sm4_key_schedule(key_bytes)

    # For decryption, reverse the round keys
    round_keys.reverse()

    # Process in blocks
    output = bytearray()
    for i in range(0, len(ciphertext_bytes), 16):
        block = ciphertext_bytes[i : i + 16]
        if len(block) < 16:
            # Should not happen for valid block cipher output unless truncated
            break

        decrypted_block = sm4_one_round(round_keys, block)
        output.extend(decrypted_block)

    return output


def pkcs7_unpad(data):
    if not data:
        return data
    padding_len = data[-1]
    if padding_len > 0 and padding_len <= 16:
        # Verify padding? JS just pops.
        return data[:-padding_len]
    return data


def decrypt_string(encrypted_b64, key_str=None):
    """解密字符串，密钥自动从服务器获取"""
    import base64

    if key_str is None:
        key_str = get_latest_key()
    import base64

    key_bytes = key_str.encode("utf-8")
    ciphertext_bytes = base64.b64decode(encrypted_b64)

    decrypted_bytes = decrypt_bytes(ciphertext_bytes, key_bytes)
    unpadded_bytes = pkcs7_unpad(decrypted_bytes)

    return unpadded_bytes.decode("utf-8")


if __name__ == "__main__":
    # Test with a dummy string if run directly
    pass
