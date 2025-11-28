from cryptography.fernet import Fernet
import os
import sys
import struct
from tqdm import tqdm

CUSTOM_EXT = ".supremecy"
CHUNK_SIZE = 64 * 1024 

def load_key():
    return open("secret.key", "rb").read()

def encrypt_file_stream(filename, key):
    f = Fernet(key)
    temp_file = filename + ".tmp"
    file_size = os.path.getsize(filename)
    
    print(f"[...] Mengunci {filename} dengan mode Chunking (Hemat RAM)...")

    with open(filename, "rb") as infile, open(temp_file, "wb") as outfile:
        with tqdm(total=file_size, unit='B', unit_scale=True, desc="Encrypting") as pbar:
            while True:
                chunk = infile.read(CHUNK_SIZE)
                if not chunk:
                    break
                
                encrypted_chunk = f.encrypt(chunk)
                chunk_len = len(encrypted_chunk)
                
                outfile.write(struct.pack('<Q', chunk_len)) 
                outfile.write(encrypted_chunk)
                
                pbar.update(len(chunk))

    os.replace(temp_file, filename + CUSTOM_EXT)
    if os.path.exists(filename):
        os.remove(filename)
        
    print(f"[LOCKED] File {filename} aman! RAM lega.")

def decrypt_file_stream(filename, key):
    f = Fernet(key)
    
    if not filename.endswith(CUSTOM_EXT):
        print("[!] Warning: Ekstensi file bukan .supremecy")
    
    original_name = filename.replace(CUSTOM_EXT, "")
    temp_file = original_name + ".tmp"
    file_size = os.path.getsize(filename)
    
    print(f"[...] Membuka {filename}...")

    try:
        with open(filename, "rb") as infile, open(temp_file, "wb") as outfile:
            with tqdm(total=file_size, unit='B', unit_scale=True, desc="Decrypting") as pbar:
                while True:
                    size_data = infile.read(8)
                    if not size_data:
                        break 
                    
                    chunk_len = struct.unpack('<Q', size_data)[0]
                    
                    encrypted_chunk = infile.read(chunk_len)
                    
                    decrypted_chunk = f.decrypt(encrypted_chunk)
                    
                    outfile.write(decrypted_chunk)

                    pbar.update(8 + chunk_len)
            
        
        os.replace(temp_file, original_name)
        if os.path.exists(filename):
            os.remove(filename)
            
        print(f"[UNLOCKED] {original_name} kembali normal!")
        
    except Exception as e:
        print(f"[ERROR] Gagal: {e}")
        if os.path.exists(temp_file):
            os.remove(temp_file)

# --- MAIN MENU ---
if __name__ == "__main__":
    if not os.path.exists("secret.key"):
        sys.exit("[!] Key tidak ditemukan.")
    
    key = load_key()
    
    print("=== PYLOCKER BY Dex Supremecy ===")
    print("1. Encrypt")
    print("2. Decrypt")
    
    pilihan = input("Pilih 1/2: ")
    target = input("File target: ")
    
    if os.path.exists(target):
        if pilihan == "1":
            encrypt_file_stream(target, key)
        elif pilihan == "2":
            decrypt_file_stream(target, key)
    else:
        print("[!] File ga ada.")