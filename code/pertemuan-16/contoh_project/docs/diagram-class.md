# Diagram Class — Sistem Peminjaman Ruang

Diagram berikut menggambarkan class pada contoh project.

```mermaid
classDiagram
    class Ruang {
        +kode
        +nama
        +kapasitas
    }

    class Peminjaman {
        +kode
        +kode_ruang
        +pemohon
        +status
        +ubah_status(status_baru)
    }

    class LayananPeminjaman {
        -ruang
        -peminjaman
        +tambah_ruang(ruang)
        +cari_ruang(kode)
        +hapus_ruang(kode)
        +ajukan(peminjaman)
        +cari_peminjaman(kode)
        +ubah_status(kode, status_baru)
    }

    LayananPeminjaman "1" o-- "0..*" Ruang : mengelola
    LayananPeminjaman "1" o-- "0..*" Peminjaman : mengelola
    Peminjaman "0..*" --> "1" Ruang : merujuk melalui kode
```

`LayananPeminjaman` mengelola collection ruang dan pengajuan. Penghapusan ruang ditolak jika masih memiliki pengajuan berstatus `diajukan` atau `disetujui`.
