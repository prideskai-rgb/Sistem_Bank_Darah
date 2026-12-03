"""Data demo: mengisi repositori dengan data fiktif (kantong aman, hampir dan sudah kedaluwarsa)."""
from datetime import date, timedelta

from models.donor import Donor
from models.golongan_darah import GolonganDarah
from models.hasil_pendonoran import HasilPendonoran
from models.kantong_darah import KantongDarah
from models.komponen_darah import buat_komponen
from models.status import JenisKelamin


def _buat_id(awalan, daftar):
    return f"{awalan}{len(daftar) + 1:03d}"


def isi_data_demo(repositori, stok, hari_ini):
    """Isi data fiktif ke repositori dan stok.

    Dibuat langsung (tanpa Pendonoran/aturan) agar data demo tidak bergantung pada kode lain.
    """
    masa_sel = buat_komponen("Sel Darah Merah").masa_simpan()
    masa_plasma = buat_komponen("Plasma").masa_simpan()
    contoh = [  # nama, golongan, jenis kelamin, berat, komponen, hari sejak donor
        ("Andi Wijaya", GolonganDarah.O_POSITIF, JenisKelamin.LAKI_LAKI, 68, "Sel Darah Merah", 5),
        ("Sari Lestari", GolonganDarah.A_POSITIF, JenisKelamin.PEREMPUAN, 55, "Sel Darah Merah", masa_sel - 3),
        ("Budi Hartono", GolonganDarah.B_POSITIF, JenisKelamin.LAKI_LAKI, 72, "Sel Darah Merah", masa_sel + 4),
        ("Dewi Anggraini", GolonganDarah.AB_POSITIF, JenisKelamin.PEREMPUAN, 58, "Plasma", 10),
        ("Rahmat Hidayat", GolonganDarah.O_NEGATIF, JenisKelamin.LAKI_LAKI, 75, "Sel Darah Merah", 12),
        ("Maya Putri", GolonganDarah.A_NEGATIF, JenisKelamin.PEREMPUAN, 52, "Plasma", masa_plasma - 4),
    ]
    for nama, golongan, kelamin, berat, nama_komponen, hari_lalu in contoh:
        lahir = date(hari_ini.year - 26, 6, 15)
        donor = Donor(_buat_id("D", repositori.semua_donor()), nama, lahir, kelamin, berat, golongan)
        tanggal = hari_ini - timedelta(days=hari_lalu)
        kantong = KantongDarah(_buat_id("K", repositori.semua_kantong()),
                               _buat_id("P", repositori.semua_pendonoran()),
                               golongan, tanggal, buat_komponen(nama_komponen))
        donor.tambah_riwayat(tanggal)
        repositori.simpan_donor(donor)
        repositori.simpan_pendonoran(
            HasilPendonoran(kantong.id_pendonoran, donor.id_donor, tanggal, nama_komponen, kantong=kantong))
        stok.tambah_kantong(kantong)