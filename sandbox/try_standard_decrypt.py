
import sys
import os

# Add parent dir to path to import custom_crypto
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

import custom_crypto

# Monkey patch sm4_one_round to use standard transform
def sm4_one_round_standard(sk, block_bytes):
    def bytes_to_u32_js(b, off):
        res = (b[off] << 24) | (b[off+1] << 16) | (b[off+2] << 8) | b[off+3]
        return custom_crypto.to_int32(res)

    state = [
        bytes_to_u32_js(block_bytes, 0),
        bytes_to_u32_js(block_bytes, 4),
        bytes_to_u32_js(block_bytes, 8),
        bytes_to_u32_js(block_bytes, 12)
    ]
    
    for i in range(32):
        # JS: w0 ^ T(w1^w2^w3^ki)
        mid = custom_crypto.to_int32(state[1] ^ state[2] ^ state[3] ^ sk[i])
        
        # USE STANDARD TRANSFORM HERE
        t = custom_crypto.non_linear_transform_standard(mid)
        
        l_t = custom_crypto.linear_transform(t)
        new_word = custom_crypto.to_int32(state[0] ^ l_t)
        
        state.append(new_word)
        state.pop(0)

    res_words = [state[3], state[2], state[1], state[0]]
    
    import struct
    output = bytearray()
    for w in res_words:
        output.extend(struct.pack(">i", w)) 
    return output

# Apply patch
custom_crypto.sm4_one_round = sm4_one_round_standard

def test():
    encrypted_file = "../encrypted_files/encrypted_CusUsedTo.txt"
    if not os.path.exists(encrypted_file):
        encrypted_file = "encrypted_files/encrypted_CusUsedTo.txt"
    
    if not os.path.exists(encrypted_file):
        print(f"File not found: {encrypted_file}")
        return

    with open(encrypted_file, 'r', encoding='utf-8') as f:
        encrypted_data = f.read().strip()

    try:
        decrypted = custom_crypto.decrypt_string(encrypted_data)
        print("SUCCESS with standard transform!")
        print(decrypted[:200])
    except Exception as e:
        print(f"FAILED with standard transform: {e}")

if __name__ == "__main__":
    test()
