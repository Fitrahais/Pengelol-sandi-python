
import json
import os
import secrets
import string
import base64
import hashlib

FILE = "password_manager.json"
MASTER_PASSWORD = input("Buat password utama: ")

KEY = hashlib.sha256(
    MASTER_PASSWORD.encode()
).digest()

def encrypt(text):
    data = text.encode()
    result = bytes(
        b ^ KEY[i % len(KEY)]
        for i, b in enumerate(data)
    )
    return base64.b64encode(result).decode()

def decrypt(text):
    data = base64.b64decode(text)
    result = bytes(
        b ^ KEY[i % len(KEY)]
        for i, b in enumerate(data)
    )
    return result.decode()

def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(chars) for _ in range(16))

def main():
    data = load_data()

    while True:
        print("\n===== PASSWORD MANAGER =====")
        print("1. Tambah akun")
        print("2. Lihat semua akun")
        print("3. Cari akun")
        print("4. Hapus akun")
        print("5. Buat password otomatis")
        print("6. Keluar")

        pilihan = input("\nPilih menu: ")

        if pilihan == "1":
            akun = input("Nama akun: ")
            username = input("Username/email: ")

            print("1. Password sendiri")
            print("2. Password otomatis")

            metode = input("Pilih: ")

            if metode == "2":
                password = generate_password()
                print("Password:", password)
            else:
                password = input("Masukkan password: ")

            data[akun] = {
                "username": username,
                "password": encrypt(password)
            }

            save_data(data)
            print("Akun berhasil disimpan!")

        elif pilihan == "2":
            for akun, info in data.items():
                print("\nAkun:", akun)
                print("Username:", info["username"])
                print("Password:", decrypt(info["password"]))

        elif pilihan == "3":
            akun = input("Cari nama akun: ")

            if akun in data:
                print("Username:", data[akun]["username"])
                print("Password:", decrypt(data[akun]["password"]))
            else:
                print("Akun tidak ditemukan!")

        elif pilihan == "4":
            akun = input("Nama akun yang dihapus: ")

            if akun in data:
                del data[akun]
                save_data(data)
                print("Akun berhasil dihapus!")
            else:
                print("Akun tidak ditemukan!")

        elif pilihan == "5":
            print("Password baru:", generate_password())

        elif pilihan == "6":
            print("Terima kasih telah menggunakan Password Manager!")
            break

        else:
            print("Pilihan tidak valid!")

main()
