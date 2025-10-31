# ==============================
# Kalkulator Statistik Sederhana
# ==============================

def hitung_statistik(angka_list):
    jumlah = len(angka_list)
    total = sum(angka_list)
    rata = total / jumlah
    maks = max(angka_list)
    minim = min(angka_list)
    genap = len([x for x in angka_list if x % 2 == 0])
    ganjil = jumlah - genap

    print("\n=== HASIL PERHITUNGAN STATISTIK ===")
    print(f"Rata-rata  : {rata:.2f}")
    print(f"Maksimum   : {maks}")
    print(f"Minimum    : {minim}")
    print(f"Jumlah data: {jumlah}")
    print(f"Angka genap: {genap}")
    print(f"Angka ganjil: {ganjil}")

def main():
    try:
        data_input = input("Masukkan daftar angka (pisahkan dengan koma): ")
        angka_list = [float(x.strip()) for x in data_input.split(",")]
        hitung_statistik(angka_list)
    except ValueError:
        print("Input tidak valid! Pastikan hanya angka dipisahkan dengan koma.")

# Jalankan program
main()