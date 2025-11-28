from cryptography.fernet import Fernet

def generate_key():
    """
    Fungsi ini cuma jalan sekali buat bikin kunci.
    Kalau kunci ini hilang, file yang dikunci GAK BISA DIBUKA selamanya.
    """
    
    # 1. Generate key
    key = Fernet.generate_key()

    # 2. Simpan ke file
    with open ("secret.key", "wb") as key_file:
        key_file.write(key)

    print("[SUCCESS] Kunci rahasia telah dibuat: 'secret.key'")
    print("JANGAN SAMPAI HILANG! Simpan baik-baik.")

if __name__ == "__main__":
    generate_key()