
import os
import sys
from custom_sm4 import decrypt_string

def test_decryption():
    # Try to find an encrypted file
    encrypted_file = "encrypted_files/encrypted_CusUsedTo.txt"
    if not os.path.exists(encrypted_file):
        encrypted_file = "../encrypted_files/encrypted_CusUsedTo.txt"
    
    if not os.path.exists(encrypted_file):
        print(f"Error: Could not find {encrypted_file}")
        return

    with open(encrypted_file, 'r', encoding='utf-8') as f:
        encrypted_data = f.read().strip()

    print(f"Read encrypted data, length: {len(encrypted_data)}")
    
    try:
        decrypted = decrypt_string(encrypted_data)
        print("Decryption successful!")
        print(f"Decrypted length: {len(decrypted)}")
        print("First 100 characters of decrypted data:")
        print(decrypted[:100])
        
        # Verify if it's JSON
        import json
        try:
            json.loads(decrypted)
            print("Verified: Decrypted data is valid JSON.")
        except json.JSONDecodeError as je:
            print(f"Warning: Decrypted data is not valid JSON. {je}")
            # print(decrypted) # Be careful with large output
            
    except Exception as e:
        print(f"Decryption failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_decryption()
