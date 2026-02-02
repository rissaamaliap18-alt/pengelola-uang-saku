import json

riwayat = []

def load_data():
    global saldo, riwayat
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
            saldo = data.get("saldo", 0)
            riwayat = data.get("riwayat", [])
    except FileNotFoundError:
        saldo = 0
        riwayat = []

def save_data():
    with open("data.json", "w") as file:
        json.dump({"saldo": saldo, "riwayat": riwayat}, file)

load_data()

def tambah_pemasukan():
    global saldo
    jumlah = float(input("Masukkan jumlah pemasukan: "))
    saldo += jumlah
    riwayat.append({"jenis": "pemasukan", "jumlah": jumlah})
    print("Pemasukan berhasil ditambahkan.")

def tambah_pengeluaran():
    global saldo
    jumlah = float(input("Masukkan jumlah pengeluaran: "))
    if saldo >= jumlah:
        saldo -= jumlah
        riwayat.append({"jenis": "pengeluaran", "jumlah": jumlah})
        print("Pengeluaran berhasil dikurangkan.")
    else:
        print("Saldo tidak cukup untuk pengeluaran tersebut.")

def lihat_saldo():
    print(f"Saldo saat ini: {saldo}")

def laporan():
    total_pemasukan = sum(t["jumlah"] for t in riwayat if t["jenis"] == "pemasukan")
    total_pengeluaran = sum(t["jumlah"] for t in riwayat if t["jenis"] == "pengeluaran")
    print(f"Total Pemasukan: {total_pemasukan}")
    print(f"Total Pengeluaran: {total_pengeluaran}")
    print("Riwayat Transaksi:")
    for t in riwayat:
        print(f"- {t['jenis'].capitalize()}: {t['jumlah']}")

def menu():
    print("=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Laporan")
    print("5. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_pemasukan()
    elif pilihan == "2":
        tambah_pengeluaran()
    elif pilihan == "3":
        lihat_saldo()
    elif pilihan == "4":
        laporan()
    elif pilihan == "5":
        save_data()
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid")