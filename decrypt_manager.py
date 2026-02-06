#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import glob
from custom_crypto import decrypt_string

ENCRYPTED_DIR = "encrypted_files"
DECRYPTED_DIR = "decrypted_json"

def decrypt_all_files():
    # Ensure decrypted directory exists
    if not os.path.exists(DECRYPTED_DIR):
        os.makedirs(DECRYPTED_DIR)

    # Find all encrypted files
    encrypted_files = glob.glob(os.path.join(ENCRYPTED_DIR, "encrypted_*.txt"))
    
    if not encrypted_files:
        print(f"No encrypted files found in {ENCRYPTED_DIR}")
        return

    print(f"Found {len(encrypted_files)} encrypted files.")

    for file_path in encrypted_files:
        filename = os.path.basename(file_path)
        # Extract base name (e.g., "encrypted_CusUsedTo.txt" -> "CusUsedTo")
        base_name = filename.replace("encrypted_", "").replace(".txt", "")
        output_filename = f"{base_name}.json"
        output_path = os.path.join(DECRYPTED_DIR, output_filename)

        print(f"Processing {filename} -> {output_filename}...")

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                encrypted_data = f.read().strip()
            
            if not encrypted_data:
                print(f"  Skipping empty file: {filename}")
                continue

            decrypted_data = decrypt_string(encrypted_data)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(decrypted_data)
            
            print(f"  Success! Wrote {len(decrypted_data)} chars.")

        except Exception as e:
            print(f"  Failed to decrypt {filename}: {e}")

    print("\nBatch decryption completed.")

if __name__ == "__main__":
    decrypt_all_files()
