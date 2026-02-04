import json
import os
from datetime import datetime

DATA_FILE = "data.json"

saldo = 0
history = []


def load_data():
    global saldo, history
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                saldo = float(data.get("saldo", 0))
                history = data.get("history", [])
        except (json.JSONDecodeError, ValueError):
            saldo = 0
            history = []
    else:
        saldo = 0
        history = []


def save_data():
    tmp_file = DATA_FILE + ".tmp"
    with open(tmp_file, "w", encoding="utf-8") as f:
        json.dump({"saldo": saldo, "history": history}, f)
    os.replace(tmp_file, DATA_FILE)


def tambah_pemasukan():
    global saldo, history
    try:
        jumlah = float(input("Masukkan jumlah pemasukan: "))
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0.")
            return
    except ValueError:
        print("Input tidak valid. Masukkan angka.")
        return

    saldo += jumlah
    history.append({"timestamp": datetime.now().isoformat(), "type": "pemasukan", "amount": jumlah})
    save_data()
    print(f"Pemasukan sebesar Rp{jumlah:.2f} berhasil ditambahkan.")

def tambah_pengeluaran():
    global saldo, history
    try:
        jumlah = float(input("Masukkan jumlah pengeluaran: "))
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0.")
            return
    except ValueError:
        print("Input tidak valid. Masukkan angka.")
        return

    if jumlah > saldo:
        print("Saldo tidak cukup.")
        return

    saldo -= jumlah
    history.append({"timestamp": datetime.now().isoformat(), "type": "pengeluaran", "amount": jumlah})
    save_data()
    print(f"Pengeluaran sebesar Rp{jumlah:.2f} berhasil dikurangi.")

def lihat_saldo():
    print("=== Saldo Saat Ini ===")
    print(f"Rp{saldo:,.2f}")


def laporan():
    if not history:
        print("Belum ada transaksi.")
        return

    total_in = sum(item.get('amount', 0) for item in history if item.get('type') == 'pemasukan')
    total_out = sum(item.get('amount', 0) for item in history if item.get('type') == 'pengeluaran')

    print("=== Laporan Transaksi ===")
    print(f"Total Pemasukan: Rp{total_in:,.2f}")
    print(f"Total Pengeluaran: Rp{total_out:,.2f}")
    print("--- Daftar Transaksi ---")
    for i, item in enumerate(history, 1):
        t = item.get('timestamp', '')
        t_display = t.replace('T', ' ')[:19] if 'T' in t else t
        typ = item.get('type', '')
        amt = item.get('amount', 0)
        print(f"{i}. {t_display} - {typ.title()} - Rp{amt:,.2f}")


def menu():
    print("=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Laporan")
    print("5. Keluar")

load_data()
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