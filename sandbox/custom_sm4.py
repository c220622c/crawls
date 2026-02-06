
import struct

# Custom SM4 Constants
SBOX = [
    0xc7, 0xd3, 0x8d, 0x98, 0x4d, 0x1e, 0x08, 0x69, 0x94, 0x47, 0xf0, 0xec, 0x4b, 0x70, 0x3b, 0xc4,
    0x12, 0x7b, 0x65, 0xc5, 0x47, 0xe4, 0x92, 0x38, 0x1c, 0xd9, 0x3b, 0x7d, 0x83, 0xca, 0xea, 0x18,
    0x6d, 0x20, 0x64, 0xb3, 0x44, 0xa6, 0xd9, 0xd7, 0x95, 0xe0, 0xfd, 0x85, 0xd1, 0xca, 0xe9, 0xdd,
    0x4f, 0x79, 0x58, 0x1f, 0xbf, 0xdd, 0x54, 0x7f, 0x64, 0xc8, 0xc8, 0x51, 0xa8, 0x72, 0x7d, 0x09,
    0x4a, 0x13, 0xb4, 0x41, 0x51, 0xc7, 0xa1, 0x83, 0x35, 0x14, 0x3e, 0x59, 0x48, 0xe8, 0x58, 0xe7,
    0x80, 0x09, 0xc9, 0x3e, 0x81, 0xbe, 0x16, 0xd2, 0xc8, 0x4e, 0x5a, 0x36, 0x64, 0xf2, 0x91, 0xb8,
    0xc3, 0x58, 0x72, 0x2b, 0x69, 0x93, 0x3f, 0x5b, 0x9e, 0x0e, 0xb2, 0x04, 0xa6, 0x89, 0xda, 0xab,
    0x0d, 0xa4, 0xca, 0x1b, 0xdf, 0xc7, 0x9c, 0xc2, 0xb7, 0xb1, 0xf7, 0x8b, 0x74, 0x88, 0x5c, 0xcc,
    0xbb, 0x39, 0x1b, 0xc7, 0x28, 0x2e, 0xdb, 0x6a, 0x80, 0x7a, 0xbf, 0xae, 0xe6, 0x3b, 0xc2, 0x01,
    0xc1, 0x74, 0x93, 0xa2, 0x37, 0xb4, 0xa6, 0x49, 0x66, 0x79, 0x6d, 0x24, 0xbe, 0xef, 0xbe, 0x93,
    0x95, 0xed, 0x21, 0x40, 0x0a, 0x56, 0x9c, 0x8f, 0x89, 0xd9, 0x9e, 0x1a, 0x72, 0xb2, 0xb0, 0x89,
    0x54, 0x91, 0x2b, 0xde, 0xe4, 0x8a, 0xba, 0xb4, 0x9a, 0xde, 0x60, 0x2c, 0xc1, 0x14, 0x14, 0x28,
    0x90, 0x5c, 0x08, 0xd4, 0x62, 0xd8, 0x95, 0x51, 0xc9, 0xa2, 0x72, 0x47, 0xf0, 0xb2, 0xb6, 0x34,
    0x31, 0xe0, 0x2c, 0x53, 0x3f, 0xa8, 0xc5, 0xe5, 0x36, 0xef, 0x34, 0xf4, 0x21, 0x7e, 0xde, 0xc4,
    0x54, 0x3e, 0x6a, 0xc2, 0x73, 0xac, 0xb5, 0xce, 0x19, 0xe7, 0xdd, 0xa7, 0x63, 0x96, 0x4a, 0x97,
    0xb2, 0xaa, 0x04, 0xb6, 0xc2, 0x50, 0xc0, 0x29, 0x04, 0xbc, 0x33, 0x0f, 0x2b, 0x58, 0xef, 0xdd
]

CK = [
    0x163f29f8, 0x62874935, 0x55a4ee2b, 0x537f6bb0, 0x5cece99d, 0x962392c5, 0x229e1fef,
    0x1c70ef8b, 0x7e9f2781, 0xdfdaf135, 0xf568e731, 0xea1ea917, 0x07ff9bc, 0x4dc8fa2f,
    0xaa5ef1ef, 0x7ff1f8e3, 0x2a82c33e, 0xecd901f2, 0x41246414, 0xc3b093c0, 0x0b8d080e,
    0x2b5a94bd, 0xf27c6f7a, 0xd22b0f36, 0x2e45d880, 0x5a6c5d80, 0xea1cb4d7, 0x16f446fb,
    0x1542e32b, 0x878e50e1, 0xbd45321e, 0xf5ea4603
]

FK = [0x57c4ff78, 0xa8f18ae4, 0xd2f1fce5, 0x340be533]


def to_int32(x):
    """Convert a Python integer to a 32-bit signed integer (like JS)."""
    x = x & 0xffffffff
    if x & 0x80000000:
        return x - 0x100000000
    return x


def rotl(x, n):
    """JS-like bitwise rotation (using signed right shift)."""
    x = to_int32(x)
    # JS: (x << n) | (x >> (32 - n))
    res = (x << n) | (x >> (32 - n))
    return res & 0xffffffff


def non_linear_transform_custom(x):
    """Custom non-linear transform matching the round function in JS."""
    # Bytes are extracted using signed shift in JS, but masked with 0xFF
    b0 = (to_int32(x) >> 24) & 0xff
    b1 = (to_int32(x) >> 16) & 0xff
    b2 = (to_int32(x) >> 8) & 0xff
    b3 = to_int32(x) & 0xff
    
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
    
    return (res0 | res1 | res2 | res3) & 0xffffffff


def non_linear_transform_standard(x):
    """Standard SM4 non-linear transform (S-Box each byte)."""
    b0 = (to_int32(x) >> 24) & 0xff
    b1 = (to_int32(x) >> 16) & 0xff
    b2 = (to_int32(x) >> 8) & 0xff
    b3 = to_int32(x) & 0xff
    
    sb0 = SBOX[b0]
    sb1 = SBOX[b1]
    sb2 = SBOX[b2]
    sb3 = SBOX[b3]
    
    res0 = to_int32(sb0 << 24)
    res1 = to_int32(sb1 << 16)
    res2 = to_int32(sb2 << 8)
    res3 = to_int32(sb3)
    
    return (res0 | res1 | res2 | res3) & 0xffffffff


def linear_transform_key(x):
    # JS: x ^ rotl(x, 13) ^ rotl(x, 23)
    # All ^ and results in JS are 32-bit signed
    x = to_int32(x)
    r1 = to_int32(rotl(x, 13))
    r2 = to_int32(rotl(x, 23))
    return (x ^ r1 ^ r2) & 0xffffffff


def linear_transform(x):
    # JS: x ^ rotl(x, 2) ^ rotl(x, 10) ^ rotl(x, 18) ^ rotl(x, 24)
    x = to_int32(x)
    r1 = to_int32(rotl(x, 2))
    r2 = to_int32(rotl(x, 10))
    r3 = to_int32(rotl(x, 18))
    r4 = to_int32(rotl(x, 24))
    return (x ^ r1 ^ r2 ^ r3 ^ r4) & 0xffffffff


def sm4_key_schedule(key_bytes):
    # JS bytesToUint32 returns signed 32-bit
    def bytes_to_u32_js(b, off):
        res = (b[off] << 24) | (b[off+1] << 16) | (b[off+2] << 8) | b[off+3]
        return to_int32(res)

    k = [0] * 36
    k[0] = bytes_to_u32_js(key_bytes, 0) ^ to_int32(FK[0])
    k[1] = bytes_to_u32_js(key_bytes, 4) ^ to_int32(FK[1])
    k[2] = bytes_to_u32_js(key_bytes, 8) ^ to_int32(FK[2])
    k[3] = bytes_to_u32_js(key_bytes, 12) ^ to_int32(FK[3])
    # Apply mask after XOR to stay in 32-bit range
    for i in range(4): k[i] = to_int32(k[i])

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
        res = (b[off] << 24) | (b[off+1] << 16) | (b[off+2] << 8) | b[off+3]
        return to_int32(res)

    state = [
        bytes_to_u32_js(block_bytes, 0),
        bytes_to_u32_js(block_bytes, 4),
        bytes_to_u32_js(block_bytes, 8),
        bytes_to_u32_js(block_bytes, 12)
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
        output.extend(struct.pack(">i", w)) # Using 'i' for signed 32-bit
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
        block = ciphertext_bytes[i:i+16]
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


def decrypt_string(encrypted_b64, key_str="1F3uPfGyhj3uSnfW"):
    import base64
    
    key_bytes = key_str.encode('utf-8')
    ciphertext_bytes = base64.b64decode(encrypted_b64)
    
    decrypted_bytes = decrypt_bytes(ciphertext_bytes, key_bytes)
    unpadded_bytes = pkcs7_unpad(decrypted_bytes)
    
    return unpadded_bytes.decode('utf-8')


if __name__ == "__main__":
    # Test with a dummy string if run directly
    pass
