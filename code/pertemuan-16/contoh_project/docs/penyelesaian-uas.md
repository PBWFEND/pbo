# Penyelesaian UAS — Sistem Peminjaman Ruang

> Contoh ringkas untuk menunjukkan dokumen penyelesaian individual. Ganti placeholder identitas dan tulis hasil berdasarkan project yang Anda kerjakan sendiri.

## Identitas

| Keterangan | Isi |
| ---------- | --- |
| Nama project | Sistem Peminjaman Ruang |
| Nama mahasiswa | `[isi nama Anda]` |
| NIM | `[isi NIM Anda]` |
| Python | Python 3 |

## Masalah dan Kebutuhan

Project ini mengelola data ruang dan pengajuan peminjaman. Kebutuhan utamanya adalah membuat dan mencari ruang, membuat pengajuan, mengubah status, serta menolak penghapusan ruang yang masih memiliki pengajuan aktif.

## Desain dan Implementasi

- `Ruang` menyimpan kode, nama, dan kapasitas ruang serta memvalidasi data awal.
- `Peminjaman` menyimpan kode pengajuan, kode ruang, pemohon, dan status.
- `LayananPeminjaman` mengelola collection serta operasi yang melibatkan beberapa object.
- Diagram class: [`diagram-class.md`](diagram-class.md).

## Testing

Project memiliki enam test otomatis. Hasil dan rincian skenario tercantum di [`test-case.md`](test-case.md). Jalankan test dengan `python3 -m unittest discover -s tests -v`.

## Batasan

Data hanya disimpan selama aplikasi berjalan. Contoh ini belum memiliki autentikasi atau penyimpanan persisten.

## Refleksi dan Bantuan AI

Jelaskan keputusan desain, kendala yang Anda temukan, dan bagaimana Anda memverifikasi implementasi. Jika menggunakan AI, catat tool, tujuan, dan verifikasi yang dilakukan. Jangan mengisi bagian ini dengan klaim yang belum Anda buktikan.
