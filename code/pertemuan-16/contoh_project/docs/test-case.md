# Test Case — Sistem Peminjaman Ruang

Hasil berikut sesuai dengan enam test otomatis pada `tests/test_peminjaman.py`.

| ID | Skenario | Kondisi awal | Input | Expected result | Actual result | Status |
| -- | -------- | ------------ | ----- | --------------- | ------------- | ------ |
| TC-01 | Membuat ruang valid | Belum ada object ruang | `R001`, `Lab 1`, kapasitas `30` | Object ruang dibuat | Object ruang dibuat | Lulus |
| TC-02 | Kapasitas tidak valid | Belum ada object ruang | Kapasitas `0` | `ValueError` terjadi | `ValueError` terjadi | Lulus |
| TC-03 | Membuat, mencari, dan mengubah pengajuan | Ruang `R001` tersedia | Pengajuan `P001`, status baru `disetujui` | Pengajuan ditemukan dengan status baru | Pengajuan ditemukan dengan status `disetujui` | Lulus |
| TC-04 | Identifier pengajuan duplikat | Pengajuan `P001` sudah tersimpan | Tambah `P001` kembali | `DataDuplikatError` terjadi | `DataDuplikatError` terjadi | Lulus |
| TC-05 | Menghapus ruang tanpa pengajuan aktif | Ruang `R001` tersedia | Hapus `R001` | Operasi berhasil dan ruang tidak ditemukan | Mengembalikan `True`; ruang tidak ditemukan | Lulus |
| TC-06 | Menghapus ruang dengan pengajuan aktif | Pengajuan `P001` berstatus `diajukan` untuk `R001` | Hapus `R001` | Operasi ditolak dan ruang tetap tersedia | Mengembalikan `False`; ruang tetap tersedia | Lulus |

Jalankan kembali test setelah mengubah project, lalu perbarui kolom actual result berdasarkan hasil yang benar-benar diperoleh.
