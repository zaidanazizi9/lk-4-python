# ==============================
# Aplikasi Pendaftaran Mahasiswa Baru
# ==============================

mahasiswa = {}

def tambah_mahasiswa():
    nim = input("Masukkan NIM: ")
    if nim in mahasiswa:
        print("NIM sudah terdaftar!")
        return
    
    nama = input("Masukkan Nama: ")
    prodi = input("Masukkan Program Studi: ")
    try:
        ipk = float(input("Masukkan IPK: "))
    except ValueError:
        print("IPK harus berupa angka desimal.")
        return
    
    mahasiswa[nim] = {
        "Nama": nama,
        "Prodi": prodi,
        "IPK": ipk
    }
    print("Mahasiswa berhasil ditambahkan!\n")

def tampilkan_semua():
    if not mahasiswa:
        print("Belum ada data mahasiswa.\n")
        return
    print("\n=== Data Semua Mahasiswa ===")
    for nim, data in mahasiswa.items():
        print(f"NIM: {nim}")
        print(f"Nama: {data['Nama']}")
        print(f"Prodi: {data['Prodi']}")
        print(f"IPK: {data['IPK']}\n")

def cari_mahasiswa():
    nim = input("Masukkan NIM yang ingin dicari: ")
    if nim in mahasiswa:
        data = mahasiswa[nim]
        print(f"\n Data ditemukan:")
        print(f"NIM: {nim}")
        print(f"Nama: {data['Nama']}")
        print(f"Prodi: {data['Prodi']}")
        print(f"IPK: {data['IPK']}\n")
    else:
        print("Data tidak ditemukan.\n")

def hapus_mahasiswa():
    nim = input("Masukkan NIM yang ingin dihapus: ")
    if nim in mahasiswa:
        del mahasiswa[nim]
        print("Data berhasil dihapus.\n")
    else:
        print("NIM tidak ditemukan.\n")

def menu():
    while True:
        print("=== MENU PENDAFTARAN MAHASISWA BARU ===")
        print("1. Tambah Mahasiswa")
        print("2. Tampilkan Semua Mahasiswa")
        print("3. Cari Mahasiswa berdasarkan NIM")
        print("4. Hapus Mahasiswa berdasarkan NIM")
        print("5. Keluar")
        
        pilihan = input("Pilih menu (1-5): ")
        print()
        
        if pilihan == "1":
            tambah_mahasiswa()
        elif pilihan == "2":
            tampilkan_semua()
        elif pilihan == "3":
            cari_mahasiswa()
        elif pilihan == "4":
            hapus_mahasiswa()
        elif pilihan == "5":
            print("Terima kasih telah menggunakan program ini.")
            break
        else:
            print("Pilihan tidak valid.\n")

# Jalankan program
menu()