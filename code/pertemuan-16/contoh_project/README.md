# Contoh Final Project Individual — Sistem Peminjaman Ruang

Contoh ini memperlihatkan struktur berkas dan implementasi minimum final project OOP individual. Gunakan sebagai referensi, bukan sebagai project siap kumpul. Saat mengadaptasinya, tulis identitas Anda, kembangkan implementasi sendiri, jalankan kembali seluruh test, dan lengkapi refleksi.

## Identitas dan Tujuan

- **Nama mahasiswa:** `[isi nama Anda]`
- **NIM:** `[isi NIM Anda]`
- **Tujuan:** Mengelola data ruang dan pengajuan peminjaman menggunakan class dan object.
- **Pengguna sasaran:** Petugas yang mengelola ruang dan pemohon yang mengajukan peminjaman.

## Fitur dan Aturan

- Menambahkan dan mencari ruang.
- Membuat pengajuan serta mencari dan mengubah statusnya.
- Menghapus ruang hanya jika tidak memiliki pengajuan aktif.
- Menolak data wajib kosong, kapasitas tidak valid, identifier duplikat, ruang yang belum terdaftar, dan status yang tidak dikenal.

## Struktur Project

```text
contoh_project/
├── README.md
├── aplikasi.py
├── domain.py
├── layanan.py
├── tests/
│   └── test_peminjaman.py
└── docs/
    ├── diagram-class.md
    ├── penyelesaian-uas.md
    └── test-case.md
```

`Ruang` dan `Peminjaman` memodelkan data serta aturan domain. `LayananPeminjaman` mengelola collection dan aturan yang melibatkan beberapa object. Rincian relasi tersedia di [`docs/diagram-class.md`](docs/diagram-class.md).

## Menjalankan Aplikasi

Gunakan Python 3. Dari folder `contoh_project/`:

```bash
python3 aplikasi.py
```

## Menjalankan Test

Project ini menggunakan standard library saja. Jalankan:

```bash
python3 -m unittest discover -s tests -v
```

Contoh ini menyediakan enam test otomatis. Skenario, expected result, dan hasil aktual dicatat di [`docs/test-case.md`](docs/test-case.md). Sesuaikan dokumentasi dan jalankan ulang test jika implementasi diubah.

## Batasan

- Data disimpan dalam memory dan tidak bertahan setelah program berhenti.
- Aplikasi belum menyediakan autentikasi pengguna atau antarmuka grafis.
- Data pengajuan tidak dapat dihapus pada contoh ini.

## Refleksi dan Penggunaan AI

Lengkapi [`docs/penyelesaian-uas.md`](docs/penyelesaian-uas.md) sebagai bagian dari pengumpulan individual. Catat penggunaan AI dan verifikasi yang benar-benar Anda lakukan; jangan menyalin placeholder atau mengklaim hasil test yang belum dijalankan.
