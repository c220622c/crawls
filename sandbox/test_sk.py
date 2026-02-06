
import json
from custom_sm4 import sm4_key_schedule, to_int32

key = "1F3uPfGyhj3uSnfW"
key_bytes = key.encode('utf-8')
sk = sm4_key_schedule(key_bytes)
sk_signed = [to_int32(x) for x in sk]
print(json.dumps(sk_signed))
