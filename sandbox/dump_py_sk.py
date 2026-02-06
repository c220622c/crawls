
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
import custom_crypto

key_str = "1F3uPfGyhj3uSnfW"
key_bytes = key_str.encode('utf-8')

rk = custom_crypto.sm4_key_schedule(key_bytes)
print(rk)
