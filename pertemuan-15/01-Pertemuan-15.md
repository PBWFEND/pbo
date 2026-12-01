# Pertemuan 15 — Testing, Dokumentasi, dan Presentasi Mini Project

| | |
|:--|:--|
| **Mata Kuliah** | USA-WP2360214 — Pemrograman Berorientasi Objek |
| **Pertemuan** | 15 dari 16 |
| **Tanggal** | Rabu, 23 Desember 2026 |
| **CPMK** | CPMK116 |
| **Materi** | Test case, unit testing, dokumentasi, evaluasi aplikasi, dan persiapan demo |
| **Model Pembelajaran** | Project Based Learning / Case Based Learning / Praktikum |
| **Stack** | Python 3 |

> **Catatan penting:** Pertemuan 15 digunakan untuk memastikan mini project dapat diuji, dijelaskan, dan didemonstrasikan. Anda akan menulis test case, menjalankan `unittest`, memperbaiki dokumentasi, serta menyiapkan alur presentasi berbasis bukti.

---

## Daftar Isi

- [Pertemuan 15 — Testing, Dokumentasi, dan Presentasi Mini Project](#pertemuan-15--testing-dokumentasi-dan-presentasi-mini-project)
  - [Daftar Isi](#daftar-isi)
  - [1. Keterkaitan Pertemuan dengan RPS OBE](#1-keterkaitan-pertemuan-dengan-rps-obe)
  - [2. Capaian Pembelajaran Pertemuan](#2-capaian-pembelajaran-pertemuan)
  - [3. Pemantik Kasus: Bukti Pengujian yang Diperlukan Sebelum Demo](#3-pemantik-kasus-bukti-pengujian-yang-diperlukan-sebelum-demo)
  - [4. Tujuan dan Level Testing](#4-tujuan-dan-level-testing)
  - [5. Test Case dan Expected Result](#5-test-case-dan-expected-result)
  - [6. Unit Testing dengan `unittest`](#6-unit-testing-dengan-unittest)
  - [7. Pengujian Jalur Berhasil dan Jalur Gagal](#7-pengujian-jalur-berhasil-dan-jalur-gagal)
  - [8. Dokumentasi Mini Project](#8-dokumentasi-mini-project)
  - [9. Persiapan Presentasi dan Demo](#9-persiapan-presentasi-dan-demo)
  - [10. Studi Kasus Evaluasi Mini Project](#10-studi-kasus-evaluasi-mini-project)
  - [11. Latihan Terbimbing](#11-latihan-terbimbing)
  - [12. Aktivitas Kelompok](#12-aktivitas-kelompok)
  - [13. Latihan Individu](#13-latihan-individu)
  - [14. Pemanfaatan AI sebagai Coding Assistant](#14-pemanfaatan-ai-sebagai-coding-assistant)
  - [15. Kuis Formatif](#15-kuis-formatif)
  - [16. Asesmen dan Penugasan](#16-asesmen-dan-penugasan)
  - [17. Persiapan menuju Pertemuan 16](#17-persiapan-menuju-pertemuan-16)
  - [18. Referensi dan Kode Praktikum](#18-referensi-dan-kode-praktikum)

---

## 1. Keterkaitan Pertemuan dengan RPS OBE

Pertemuan 15 mendukung **CPMK116** dan `SUB-CPMK11601` pada RPS:

> Mahasiswa mampu menguji, mendokumentasikan, mengevaluasi, dan mempresentasikan aplikasi OOP.

Pertemuan 12–14 menghasilkan mini project dengan class, CRUD, validation, exception handling, dan refactoring. Pertemuan ini mengubah hasil implementasi tersebut menjadi aplikasi yang dapat diverifikasi dan dijelaskan.

```mermaid
timeline
    title Posisi Pertemuan 15 dalam Peta OOP
    section Implementasi Mini Project
        Minggu 12 : Implementasi class dan service
        Minggu 13 : CRUD dan pengelolaan data
        Minggu 14 : Validation, debugging, dan refactoring
    section Evaluasi
        Minggu 15 : Testing, dokumentasi, dan presentasi
        Minggu 16 : UAS / Pengumpulan Final Project Individual
```

---

## 2. Capaian Pembelajaran Pertemuan

Setelah mengikuti pertemuan ini, mahasiswa mampu:

| No. | Kemampuan | Indikator |
| :-: | --------- | --------- |
| 1 | Menjelaskan tujuan testing | Membedakan pengujian manual dan otomatis serta memilih skenario yang relevan |
| 2 | Menulis test case | Menentukan input, langkah, expected result, dan actual result |
| 3 | Menggunakan `unittest` | Membuat test method dengan assertion dan menjalankannya melalui Python 3 |
| 4 | Mendokumentasikan aplikasi | Menulis tujuan, instalasi, cara menjalankan, fitur, dan batasan project |
| 5 | Memaparkan hasil evaluasi | Menjelaskan alur fitur, bukti testing, dan keputusan desain secara individual |

---

## 3. Pemantik Kasus: Bukti Pengujian yang Diperlukan Sebelum Demo

Sebuah mini project yang dapat dijalankan belum tentu memenuhi seluruh kebutuhan. Mahasiswa perlu menunjukkan bukti bahwa operasi utama menghasilkan perilaku yang sesuai dan bahwa kondisi gagal ditangani secara terkendali.

Pertanyaan pemantik:

1. Fitur apa yang paling penting untuk diuji sebelum demo?
2. Bagaimana membuktikan bahwa kode duplikat ditolak?
3. Apa perbedaan `expected result` dan `actual result`?
4. Informasi apa yang harus tersedia agar orang lain dapat menjalankan project?
5. Bagaimana presentasi menjelaskan keputusan class dan relasi antar-object?

Testing tidak hanya berfungsi menemukan error. Testing juga mendokumentasikan perilaku yang diharapkan dari program, sehingga hasil pengujian dapat dijadikan bukti saat memaparkan mini project pada pertemuan ini.

---

## 4. Tujuan dan Level Testing

| Level | Fokus | Contoh |
| ----- | ----- | ------- |
| `unit test` | Satu class atau method | `Ruang` menolak kapasitas tidak valid |
| `integration test` | Interaksi beberapa object | `service` menyimpan `Peminjaman` yang memakai `Ruang` |
| `acceptance test` | Kebutuhan pengguna | Pengguna dapat membuat, membaca, dan memperbarui pengajuan |
| `manual exploratory test` | Perilaku yang belum terwakili oleh test otomatis | Mencoba urutan menu dan input tidak terduga |

Untuk mini project Python, mulailah dari `unit test` pada aturan domain dan `service`. Tambahkan `integration test` untuk alur utama. Usahakan setiap test memeriksa satu kondisi sehingga penyebab kegagalan dapat ditelusuri dengan jelas.

---

## 5. Test Case dan Expected Result

Gunakan format berikut sebelum menulis kode test:

| ID | Kondisi awal | Skenario | Input | Expected result | Actual result |
| -- | ------------ | -------- | ----- | --------------- | ------------- |
| TC-01 | Collection ruang kosong | Membuat ruang valid | `R001`, kapasitas `30` | Object tersimpan | Diisi setelah test |
| TC-02 | Belum ada object ruang | Kapasitas tidak valid | `0` | `ValueError` | Diisi setelah test |
| TC-03 | Ruang `R001` sudah tersimpan | Kode duplikat | Tambah `R001` kembali | `DataDuplikatError` | Diisi setelah test |
| TC-04 | Ruang `R001` tersedia | Mencari kode yang tidak ada | `R999` | Mengembalikan `None` | Diisi setelah test |
| TC-05 | Kapasitas `R001` adalah `30` | Mengubah kapasitas | `R001` menjadi `40` | Method berhasil dan kapasitas menjadi `40` | Diisi setelah test |
| TC-06 | Ruang `R001` tersedia | Mengubah kapasitas kode tidak ada | `R999` menjadi `40` | Method mengembalikan `False` | Diisi setelah test |

Test case yang baik menyebutkan kondisi awal, tindakan, dan hasil yang dapat diamati. `Expected result` harus ditetapkan sebelum program dijalankan agar hasil pengujian tidak dipengaruhi oleh keluaran program. Hindari `expected result` yang ambigu seperti "program berjalan dengan baik" karena tidak dapat diverifikasi secara objektif.

---

## 6. Unit Testing dengan `unittest`

`unittest` menyediakan `TestCase`, assertion, dan test runner pada standard library Python.

```python
import unittest


class TestKalkulasi(unittest.TestCase):
    def test_penjumlahan(self):
        hasil = 2 + 3
        self.assertEqual(hasil, 5)

    def test_nilai_tidak_valid(self):
        with self.assertRaises(ValueError):
            int("bukan angka")


if __name__ == "__main__":
    unittest.main()
```

Assertion yang sering digunakan:

| Assertion | Penggunaan |
| --------- | ---------- |
| `assertEqual(actual, expected)` | Membandingkan dua nilai |
| `assertTrue(value)` | Memastikan nilai hasil bernilai benar (`True`) |
| `assertIsNone(value)` | Memastikan nilai hasil adalah `None` |
| `assertRaises(Error)` | Memastikan blok kode menaikkan jenis exception yang diharapkan |

Nama test method harus diawali `test_` agar ditemukan oleh test runner.

---

## 7. Pengujian Jalur Berhasil dan Jalur Gagal

Uji dua jalur perilaku. Jalur berhasil (`happy path`) memeriksa hasil ketika input valid. Jalur gagal (`failure path`) memeriksa apakah program menolak input tidak valid dengan exception yang tepat.

Perlu dibedakan dua hal yang sering tertukar: **status test** dan **perilaku program**. Sebuah test pada jalur gagal dinyatakan **lulus** apabila program menghasilkan penolakan yang memang diharapkan. Sebaliknya, test dinyatakan **gagal** apabila program menerima input yang seharusnya ditolak atau menaikkan exception yang berbeda dari kontraknya.

```python
class TestRuang(unittest.TestCase):
    def test_kapasitas_positif_diterima(self):
        ruang = Ruang("R001", "Lab 1", 30)
        self.assertEqual(ruang.kapasitas, 30)

    def test_kapasitas_nol_ditolak(self):
        with self.assertRaises(ValueError):
            Ruang("R001", "Lab 1", 0)
```

Jangan menguji detail internal yang tidak menjadi kontrak class. Uji perilaku yang dapat diamati melalui public method, property, atau hasil exception.

---

## 8. Dokumentasi Mini Project

README mini project untuk pengumpulan individual minimal memuat:

1. nama dan tujuan aplikasi;
2. nama mahasiswa sebagai penulis project;
3. fitur utama;
4. struktur folder atau module;
5. kebutuhan Python dan cara menjalankan program;
6. cara menjalankan test;
7. contoh alur penggunaan;
8. batasan aplikasi dan rencana pengembangan;
9. sumber referensi serta penggunaan AI.

Contoh instruksi yang dapat diverifikasi:

```text
python3 aplikasi.py
python3 -m unittest discover -s tests -v
```

Dokumentasi harus sesuai dengan kondisi kode. Jangan menuliskan fitur yang belum tersedia sebagai fitur yang sudah selesai dikerjakan.

---

## 9. Persiapan Presentasi dan Demo

Susun presentasi dengan urutan berikut:

1. masalah dan pengguna sasaran;
2. kebutuhan utama dan batasan;
3. class, tanggung jawab, serta relasi object;
4. alur fitur utama;
5. potongan hasil testing;
6. demo satu skenario berhasil dan satu skenario gagal;
7. kendala, perbaikan, dan refleksi individual;
8. kesimpulan dan pengembangan berikutnya.

Demo harus menggunakan data uji yang telah disiapkan dan diverifikasi sebelumnya. Pastikan program dapat dijalankan dari kondisi awal, dan siapkan langkah pemulihan apabila input saat demo tidak sesuai dengan skenario.

---

## 10. Studi Kasus Evaluasi Mini Project

Seorang mahasiswa mengembangkan Sistem Peminjaman Ruang. Fitur utamanya adalah menambah ruang, membuat pengajuan, mengubah status, dan menolak penghapusan ruang yang masih digunakan.

```mermaid
flowchart TD
    A[Siapkan data uji] --> B[Jalankan unit test]
    B --> C{Semua test lulus?}
    C -->|Tidak| D[Catat actual result dan perbaiki kode]
    D --> B
    C -->|Ya| E[Perbarui README]
    E --> F[Demo alur utama]
    F --> G[Presentasi keputusan desain]
```

Bukti yang perlu disiapkan:

- tabel test case;
- keluaran test runner;
- README yang dapat diikuti;
- diagram class atau struktur module;
- catatan perubahan setelah evaluasi.

---

## 11. Latihan Terbimbing

Gunakan contoh pada [`../code/pertemuan-15/test_peminjaman.py`](../code/pertemuan-15/test_peminjaman.py).

```bash
python3 ../code/pertemuan-15/test_peminjaman.py
```

Kemudian lengkapi scaffold pada [`../code/pertemuan-15/latihan_testing.py`](../code/pertemuan-15/latihan_testing.py).

```bash
python3 ../code/pertemuan-15/latihan_testing.py
```

Langkah latihan:

1. baca class domain dan kontraknya;
2. tulis tabel test case untuk jalur berhasil dan gagal;
3. lengkapi test method dengan assertion yang sesuai;
4. jalankan test dan catat hasilnya;
5. tambahkan satu bagian README mini project;
6. siapkan urutan pemaparan hasil testing dan keputusan desain.

---

## 12. Aktivitas Kelompok

Bentuk kelompok kecil untuk peer review. Setiap mahasiswa tetap memiliki dan mengumpulkan project secara individual:

1. setiap mahasiswa memilih fitur dari project individualnya;
2. buat minimal dua test case untuk fitur tersebut;
3. tukarkan test case dengan kelompok lain untuk ditinjau;
4. jalankan test dan catat hasil aktual;
5. perbaiki satu bagian dokumentasi yang belum dapat diverifikasi;
6. paparkan satu keputusan desain dan bukti pengujian dalam diskusi kelas.

---

## 13. Latihan Individu

1. Buat minimal enam test case untuk mini project.
2. Implementasikan sekurang-kurangnya empat test method menggunakan `unittest`.
3. Sertakan satu test untuk exception dan satu test untuk perubahan state object.
4. Tulis README yang memuat cara menjalankan aplikasi dan test.
5. Buat catatan evaluasi berisi test yang lulus, masalah yang ditemukan, dan perbaikannya.
6. Siapkan penjelasan singkat tentang satu keputusan desain OOP.

---

## 14. Pemanfaatan AI sebagai Coding Assistant

**AI assistant (GitHub Copilot, ChatGPT, Claude, Gemini) boleh dipakai — dengan cara yang benar:**

**✅ Gunakan AI untuk:**

- Menjelaskan penggunaan assertion `unittest`.
- Mengusulkan variasi test case berdasarkan kontrak method.
- Mereview kejelasan README dan urutan demo.
- Membantu membaca pesan kegagalan test setelah Anda menjalankannya.

**❌ Hindari penggunaan AI untuk:**

- Menghasilkan seluruh test tanpa memahami expected result.
- Mengubah test agar lulus tanpa memperbaiki perilaku program.
- Menuliskan dokumentasi untuk fitur yang belum dibuat.
- Memasukkan source code atau data pribadi yang tidak boleh dibagikan.

**Etika di kelas ini:**

1. Anda wajib dapat menjelaskan setiap test dan alasan assertion yang digunakan.
2. Cantumkan penggunaan bantuan AI pada komentar kode atau refleksi. Contoh:

   ```python
   # Bantuan: GitHub Copilot — contoh penggunaan assertRaises untuk validation.
   ```

3. AI digunakan sebagai alat bantu pembelajaran. Anda tetap bertanggung jawab memahami, menjalankan, dan memverifikasi kode yang diserahkan.

---

## 15. Kuis Formatif

Kerjakan [Quiz Pertemuan 15](./02-Quiz-Pertemuan-15.md) setelah pembahasan dan praktikum. Kuis mengukur test case, `unittest`, dokumentasi, dan persiapan presentasi.

---

## 16. Asesmen dan Penugasan

| Komponen | Bentuk | Keterangan |
| --------- | ------ | ---------- |
| Test case | Tabel skenario | Input, kondisi awal, expected result, dan actual result |
| Unit testing | Program Python | Test pada jalur berhasil dan jalur gagal menggunakan `unittest` |
| Dokumentasi | README mini project | Instruksi menjalankan, fitur, struktur, dan batasan |
| Presentasi | Pemaparan mini project | Alur fitur, bukti test, dan keputusan desain individual |
| Kuis formatif | Uraian dan analisis kode | Mengukur pemahaman Pertemuan 15 |

Checklist:

- [ ] Test case mencakup jalur berhasil dan gagal.
- [ ] Test method memakai assertion yang sesuai.
- [ ] Test dapat dijalankan dengan Python 3.
- [ ] README sesuai dengan fitur yang tersedia.
- [ ] Demo memiliki data dan alur yang telah diuji.
- [ ] README menyebutkan identitas mahasiswa sebagai penulis project.
- [ ] Setiap mahasiswa dapat menjelaskan keputusan desain project-nya.

---

## 17. Persiapan menuju Pertemuan 16

Pada Pertemuan 16, setiap mahasiswa mengumpulkan final project UAS secara individual. Penilaian dilakukan dari berkas project; tidak ada presentasi, demo, atau tanya jawab untuk UAS.

Persiapkan hal berikut:

- pastikan source code dapat dijalankan mengikuti instruksi README;
- jalankan test dan lengkapi tabel dengan hasil aktual;
- lengkapi README dengan identitas penulis, tujuan, fitur, cara menjalankan, struktur, dan batasan;
- periksa diagram class dan dokumen test case agar sesuai dengan source code;
- tulis refleksi keputusan desain, keterbatasan, dan penggunaan AI jika ada;
- kumpulkan seluruh berkas sesuai petunjuk pada [Soal UAS Pertemuan 16](../pertemuan-16/02-Soal-UAS-Pertemuan-16.md).

---

## 18. Referensi dan Kode Praktikum

Referensi:

- [Python Docs — unittest](https://docs.python.org/3/library/unittest.html)
- [Python Docs — Organizing test code](https://docs.python.org/3/library/unittest.html#organizing-test-code)
- [Python Docs — doctest](https://docs.python.org/3/library/doctest.html)
- [PEP 8 — Naming Conventions](https://peps.python.org/pep-0008/)

Kode praktikum:

- [`../code/pertemuan-15/test_peminjaman.py`](../code/pertemuan-15/test_peminjaman.py) — contoh domain dan unit test dengan `unittest`.
- [`../code/pertemuan-15/latihan_testing.py`](../code/pertemuan-15/latihan_testing.py) — scaffold latihan test case dan assertion.
