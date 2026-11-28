# SISTEM MANAJEMEN KOS

# DATA KAMAR (DICTIONARY)
kamar = {
    "A01": {
        "kategori": "Ekonomi",
        "harga": 500000,
        "fasilitas": "Kasur, lemari, kipas angin, kamar mandi bersama"
    },
    "A02": {
        "kategori": "Ekonomi",
        "harga": 500000,
        "fasilitas": "Kasur, lemari, kipas angin, kamar mandi bersama"
    },
    "B01": {
        "kategori": "Standar",
        "harga": 700000,
        "fasilitas": "Kasur, lemari, AC, kamar mandi dalam"
    },
    "B02": {
        "kategori": "Standar",
        "harga": 700000,
        "fasilitas": "Kasur, lemari, AC, kamar mandi dalam"
    },
    "C01": {
        "kategori": "Premium",
        "harga": 1000000,
        "fasilitas": "Kasur, lemari, AC, meja belajar, Wi-Fi, kamar mandi dalam"
    }
}

# DATA PENGHUNI (DICTIONARY)
penghuni = {}

# DATA PEMBAYARAN (LIST)
pembayaran = []

# TUPLE KATEGORI KAMAR
kategori = ("Ekonomi", "Standar", "Premium")

# FUNGSI BANTU

def rupiah(angka):
    return "Rp" + str(angka)


def cari_penghuni(id_penghuni):
    return id_penghuni in penghuni


def cari_pembayaran(id_bayar):
    for data in pembayaran:
        if data["id"] == id_bayar:
            return True
    return False


def valid_nama(nama):
    # Hanya huruf dan spasi, tidak boleh kosong / hanya spasi
    if nama == "":
        return False
    for huruf in nama:
        if huruf not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ ":
            return False
    return True


def valid_hp(nomor_hp):
    if len(nomor_hp) < 10 or len(nomor_hp) > 15:
        return False
    for angka in nomor_hp:
        if angka < "0" or angka > "9":
            return False
    return True


def hp_sudah_dipakai(nomor_hp, kecuali_id=""):
    for id_data in penghuni:
        if id_data != kecuali_id and penghuni[id_data]["hp"] == nomor_hp:
            return True
    return False


def valid_periode(periode):
    # Format harus YYYY-MM dan bulan 01-12
    if len(periode) != 7 or periode[4] != "-":
        return False
    for angka in periode[:4] + periode[5:7]:
        if angka < "0" or angka > "9":
            return False
    tahun = int(periode[:4])
    bulan = int(periode[5:7])
    if tahun < 1 or bulan < 1 or bulan > 12:
        return False
    return True


def kamar_terisi():
    terisi = set()
    for id_data in penghuni:
        terisi.add(penghuni[id_data]["kamar"])
    return terisi


def total_dibayar(id_penghuni, periode):
    total = 0
    for data in pembayaran:
        if data["id_penghuni"] == id_penghuni and data["periode"] == periode:
            total = total + data["jumlah"]
    return total


def punya_tunggakan(id_penghuni):
    # Cek semua periode yang pernah dibayar, apakah masih ada yang belum lunas
    harga = kamar[penghuni[id_penghuni]["kamar"]]["harga"]
    periode_dicek = set()
    for data in pembayaran:
        if data["id_penghuni"] == id_penghuni:
            periode_dicek.add(data["periode"])
    for periode in periode_dicek:
        if total_dibayar(id_penghuni, periode) < harga:
            return True
    return False


def pilih_metode():
    print("Metode pembayaran:")
    print("1. Cash")
    print("2. Transfer")
    pilihan = input("Pilih metode pembayaran: ")
    if pilihan == "1":
        return "Cash"
    elif pilihan == "2":
        return "Transfer"
    return ""


def buat_id_pembayaran():
    nomor = len(pembayaran) + 1
    id_bayar = "PB" + str(nomor)
    while cari_pembayaran(id_bayar):
        nomor = nomor + 1
        id_bayar = "PB" + str(nomor)
    return id_bayar

# 1. MENAMPILKAN DATA KAMAR

def data_kamar():
    print("\n===== DATA KAMAR KOS =====")
    terisi = kamar_terisi()

    # Nested loop untuk menampilkan kamar berdasarkan kategori
    for jenis in kategori:
        print("\nKategori:", jenis)

        for nomor in kamar:
            if kamar[nomor]["kategori"] == jenis:
                if nomor in terisi:
                    status = "Terisi"
                else:
                    status = "Kosong"

                print("Nomor Kamar :", nomor)
                print("Harga       :", rupiah(kamar[nomor]["harga"]))
                print("Fasilitas   :", kamar[nomor]["fasilitas"])
                print("Status      :", status)
                print("----------------------------")

# 2. MENAMBAH PENGHUNI (CREATE)

def tambah_penghuni():
    print("===== TAMBAH PENGHUNI =====")

    terisi = kamar_terisi()

    if len(terisi) == len(kamar):
        print("Kamar sudah terisi full.")
        return

    id_penghuni = input("Masukkan ID penghuni: ")

    if id_penghuni == "":
        print("ID penghuni tidak boleh kosong!")
        return

    if id_penghuni in penghuni:
        print("ID penghuni sudah digunakan!")
        return

    nama = input("Nama penghuni: ")

    if not valid_nama(nama):
        print("Nama tidak valid! (hanya huruf dan spasi, tidak boleh kosong)")
        return

    nomor_hp = input("Masukkan nomor HP: ")

    if not valid_hp(nomor_hp):
        print("Nomor HP tidak valid.")
        return

    if hp_sudah_dipakai(nomor_hp):
        print("Nomor HP sudah terdaftar!")
        return

    data_kamar()
    nomor_kamar = input("Pilih nomor kamar: ")

    if nomor_kamar not in kamar:
        print("Nomor kamar tidak tersedia!")
        return

    if nomor_kamar in terisi:
        print("Kamar sudah ditempati!")
        return

    penghuni[id_penghuni] = {
        "nama": nama,
        "hp": nomor_hp,
        "kamar": nomor_kamar
    }

    print("Data penghuni berhasil ditambahkan!")

# 3. MENAMPILKAN PENGHUNI (READ)

def tampilkan_penghuni():
    print("===== DATA PENGHUNI =====")

    if len(penghuni) == 0:
        print("Belum ada data penghuni.")
    else:
        for id_penghuni in penghuni:
            print("ID       :", id_penghuni)
            print("Nama     :", penghuni[id_penghuni]["nama"])
            print("Nomor HP :", penghuni[id_penghuni]["hp"])
            print("Kamar    :", penghuni[id_penghuni]["kamar"])
            print("----------------------------")

# 4. MENGUBAH PENGHUNI (UPDATE)

def ubah_penghuni():
    print("\n===== UBAH DATA PENGHUNI =====")

    id_penghuni = input("Masukkan ID penghuni: ")

    if not cari_penghuni(id_penghuni):
        print("ID penghuni tidak ditemukan!")
        return

    nama = input("Masukkan nama baru: ")
    nomor_hp = input("Masukkan nomor HP baru: ")

    if not valid_nama(nama):
        print("Nama tidak valid!")
        return

    if not valid_hp(nomor_hp):
        print("Nomor HP tidak valid!")
        return

    if hp_sudah_dipakai(nomor_hp, id_penghuni):
        print("Nomor HP sudah terdaftar!")
        return

    # Pindah kamar (opsional, kosongkan jika tidak pindah)
    kamar_lama = penghuni[id_penghuni]["kamar"]
    print("Kamar saat ini:", kamar_lama)
    kamar_baru = input("Kamar baru (kosongkan jika tidak pindah): ")

    if kamar_baru != "" and kamar_baru != kamar_lama:
        if kamar_baru not in kamar:
            print("Nomor kamar tidak tersedia!")
            return
        if kamar_baru in kamar_terisi():
            print("Kamar sudah ditempati!")
            return
        if punya_tunggakan(id_penghuni):
            print("Tidak bisa pindah kamar, masih ada tunggakan!")
            return
        penghuni[id_penghuni]["kamar"] = kamar_baru

    penghuni[id_penghuni]["nama"] = nama
    penghuni[id_penghuni]["hp"] = nomor_hp

    print("Data penghuni berhasil diubah!")

# 5. MENGHAPUS PENGHUNI (DELETE)

def hapus_penghuni():
    print("\n===== HAPUS DATA PENGHUNI =====")

    id_penghuni = input("Masukkan ID penghuni: ")

    if not cari_penghuni(id_penghuni):
        print("ID penghuni tidak ditemukan!")
        return

    if punya_tunggakan(id_penghuni):
        print("Penghuni tidak bisa dihapus, masih ada tunggakan!")
        return

    del penghuni[id_penghuni]
    print("Data penghuni berhasil dihapus!")

# 6. MENAMBAH PEMBAYARAN (CREATE)

def tambah_pembayaran():
    print("\n===== TAMBAH PEMBAYARAN =====")

    id_penghuni = input("Masukkan ID penghuni: ")

    if not cari_penghuni(id_penghuni):
        print("Penghuni tidak ditemukan!")
        return

    periode = input("Periode pembayaran (YYYY-MM): ")

    if not valid_periode(periode):
        print("Periode tidak valid! Gunakan format YYYY-MM (bulan 01-12).")
        return

    metode = pilih_metode()
    if metode == "":
        print("Metode pembayaran tidak tersedia!")
        return

    print("Jenis pembayaran:")
    print("1. Cicilan")
    print("2. Lunas")
    jenis_pilihan = input("Pilih jenis pembayaran: ")

    if jenis_pilihan == "1":
        jenis = "Cicilan"
    elif jenis_pilihan == "2":
        jenis = "Lunas"
    else:
        print("Jenis pembayaran tidak tersedia!")
        return

    nomor_kamar = penghuni[id_penghuni]["kamar"]
    harga = kamar[nomor_kamar]["harga"]
    sisa = harga - total_dibayar(id_penghuni, periode)

    if sisa <= 0:
        print("Pembayaran periode ini sudah lunas!")
        return

    if jenis == "Lunas":
        jumlah = sisa
        print("Jumlah pembayaran lunas:", rupiah(jumlah))
    else:
        try:
            jumlah = int(input("Masukkan jumlah cicilan: "))
        except ValueError:
            print("Input harus berupa angka!")
            return

        if jumlah <= 0:
            print("Jumlah pembayaran harus lebih dari 0!")
            return
        if jumlah >= sisa:
            print("Jumlah cicilan harus kurang dari sisa tunggakan. Pilih Lunas jika ingin membayar semuanya.")
            return

    id_bayar = buat_id_pembayaran()

    pembayaran.append({
        "id": id_bayar,
        "id_penghuni": id_penghuni,
        "periode": periode,
        "jumlah": jumlah,
        "metode": metode,
        "jenis": jenis
    })

    print("ID Pembayaran :", id_bayar)
    print("Pembayaran berhasil dicatat!")

# 7. MENAMPILKAN PEMBAYARAN (READ)

def tampilkan_pembayaran():
    print("\n===== RIWAYAT PEMBAYARAN =====")

    if len(pembayaran) == 0:
        print("Belum ada pembayaran.")
    else:
        for data in pembayaran:
            print("ID Pembayaran :", data["id"])
            print("ID Penghuni   :", data["id_penghuni"])
            if data["id_penghuni"] in penghuni:
                print("Nama          :", penghuni[data["id_penghuni"]]["nama"])
            else:
                print("Nama          : Data penghuni sudah dihapus")
            print("Periode       :", data["periode"])
            print("Metode        :", data["metode"])
            print("Jenis         :", data["jenis"])
            print("Jumlah        :", rupiah(data["jumlah"]))
            print("----------------------------")

# 8. PELUNASAN CICILAN

def pelunasan_cicilan():
    print("\n===== PELUNASAN CICILAN =====")

    id_penghuni = input("Masukkan ID penghuni: ")

    if not cari_penghuni(id_penghuni):
        print("Penghuni tidak ditemukan!")
        return

    periode = input("Masukkan periode (YYYY-MM): ")

    if not valid_periode(periode):
        print("Periode tidak valid! Gunakan format YYYY-MM (bulan 01-12).")
        return

    nomor_kamar = penghuni[id_penghuni]["kamar"]
    harga = kamar[nomor_kamar]["harga"]
    sudah_bayar = total_dibayar(id_penghuni, periode)
    tunggakan = harga - sudah_bayar

    print("Nama penghuni :", penghuni[id_penghuni]["nama"])
    print("Kamar         :", nomor_kamar)
    print("Biaya sewa    :", rupiah(harga))
    print("Sudah dibayar :", rupiah(sudah_bayar))
    print("Tunggakan     :", rupiah(tunggakan))

    if tunggakan <= 0:
        print("Pembayaran periode ini sudah lunas!")
        return

    metode = pilih_metode()
    if metode == "":
        print("Metode pembayaran tidak tersedia!")
        return

    id_bayar = buat_id_pembayaran()
    pembayaran.append({
        "id": id_bayar,
        "id_penghuni": id_penghuni,
        "periode": periode,
        "jumlah": tunggakan,
        "metode": metode,
        "jenis": "Pelunasan"
    })

    print("ID Pembayaran :", id_bayar)
    print("Pelunasan berhasil dicatat!")
    print("Sisa tunggakan:", rupiah(0))

# 9. LAPORAN PEMASUKAN

def laporan_pemasukan():
    print("\n===== LAPORAN PEMASUKAN =====")

    if len(pembayaran) == 0:
        print("Belum ada data pemasukan.")
        return

    total_pemasukan = 0
    total_cash = 0
    total_transfer = 0
    jumlah_cicilan = 0
    jumlah_lunas = 0
    jumlah_pelunasan = 0

    for data in pembayaran:
        total_pemasukan = total_pemasukan + data["jumlah"]

        if data["metode"] == "Cash":
            total_cash = total_cash + data["jumlah"]
        else:
            total_transfer = total_transfer + data["jumlah"]

        if data["jenis"] == "Cicilan":
            jumlah_cicilan = jumlah_cicilan + 1
        elif data["jenis"] == "Lunas":
            jumlah_lunas = jumlah_lunas + 1
        else:
            jumlah_pelunasan = jumlah_pelunasan + 1

    print("Jumlah transaksi      :", len(pembayaran))
    print("Total pemasukan       :", rupiah(total_pemasukan))
    print("Pemasukan cash        :", rupiah(total_cash))
    print("Pemasukan transfer    :", rupiah(total_transfer))
    print("Transaksi cicilan     :", jumlah_cicilan)
    print("Transaksi lunas       :", jumlah_lunas)
    print("Transaksi pelunasan   :", jumlah_pelunasan)
    print("----------------------------")
    print("RINCIAN TRANSAKSI")

    for data in pembayaran:
        if data["id_penghuni"] in penghuni:
            nama = penghuni[data["id_penghuni"]]["nama"]
        else:
            nama = "Data penghuni sudah dihapus"

        print("ID             :", data["id"])
        print("Nama penghuni  :", nama)
        print("Periode        :", data["periode"])
        print("Metode         :", data["metode"])
        print("Jenis          :", data["jenis"])
        print("Jumlah         :", rupiah(data["jumlah"]))
        print("----------------------------")

############

def main():
    while True:
        print("\n======== SISTEM MANAJEMEN KOS ========")
        print("1. Data Kamar")
        print("2. Tambah Penghuni")
        print("3. Tampilkan Penghuni")
        print("4. Ubah Data Penghuni")
        print("5. Hapus Penghuni")
        print("6. Tambah Pembayaran")
        print("7. Riwayat Pembayaran")
        print("8. Pelunasan Cicilan")
        print("9. Laporan Pemasukan")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            data_kamar()
        elif pilihan == "2":
            tambah_penghuni()
        elif pilihan == "3":
            tampilkan_penghuni()
        elif pilihan == "4":
            ubah_penghuni()
        elif pilihan == "5":
            hapus_penghuni()
        elif pilihan == "6":
            tambah_pembayaran()
        elif pilihan == "7":
            tampilkan_pembayaran()
        elif pilihan == "8":
            pelunasan_cicilan()
        elif pilihan == "9":
            laporan_pemasukan()
        elif pilihan == "0":
            print("Terima kasih telah menggunakan program!")
            break
        else:
            print("Pilihan tidak tersedia!")


if __name__ == "__main__":
    main()