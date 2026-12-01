# Pertemuan 16 — UAS: Pengumpulan Final Project Individual

| | |
|:--|:--|
| **Mata Kuliah** | USA-WP2360214 — Pemrograman Berorientasi Objek |
| **Pertemuan** | 16 dari 16 |
| **Tanggal** | Rabu, 30 Desember 2026 |
| **CPMK** | CPMK116 |
| **Materi** | Evaluasi dan pengumpulan final project OOP |
| **Model Pembelajaran** | Project Based Learning |
| **Stack** | Python 3 |

> **Catatan penting:** UAS dikerjakan dan dikumpulkan secara individual. Penilaian dilakukan berdasarkan berkas project yang diserahkan. Tidak ada presentasi, demo, maupun tanya jawab.

---

## Daftar Isi

- [Pertemuan 16 — UAS: Pengumpulan Final Project Individual](#pertemuan-16--uas-pengumpulan-final-project-individual)
  - [Daftar Isi](#daftar-isi)
  - [1. Keterkaitan Pertemuan dengan RPS OBE](#1-keterkaitan-pertemuan-dengan-rps-obe)
  - [2. Capaian Pembelajaran Pertemuan](#2-capaian-pembelajaran-pertemuan)
  - [3. Konteks UAS: Menyerahkan Project yang Dapat Dievaluasi](#3-konteks-uas-menyerahkan-project-yang-dapat-dievaluasi)
  - [4. Ruang Lingkup Final Project](#4-ruang-lingkup-final-project)
  - [5. Struktur Berkas yang Dikumpulkan](#5-struktur-berkas-yang-dikumpulkan)
  - [6. Kriteria Kualitas Project](#6-kriteria-kualitas-project)
  - [7. Bukti Testing dan Dokumentasi](#7-bukti-testing-dan-dokumentasi)
  - [8. Evaluasi Mandiri Sebelum Pengumpulan](#8-evaluasi-mandiri-sebelum-pengumpulan)
  - [9. Rubrik Penilaian UAS](#9-rubrik-penilaian-uas)
  - [10. Studi Kasus Evaluasi Project](#10-studi-kasus-evaluasi-project)
  - [11. Latihan Terbimbing](#11-latihan-terbimbing)
  - [12. Aktivitas Individu](#12-aktivitas-individu)
  - [13. Latihan Individu](#13-latihan-individu)
  - [14. Pemanfaatan AI sebagai Coding Assistant](#14-pemanfaatan-ai-sebagai-coding-assistant)
  - [15. Soal UAS](#15-soal-uas)
  - [16. Asesmen dan Pengumpulan](#16-asesmen-dan-pengumpulan)
  - [18. Referensi dan Kode Praktikum](#18-referensi-dan-kode-praktikum)
  - [24. Refleksi Akhir dan Arah Lanjutan](#24-refleksi-akhir-dan-arah-lanjutan)

---

## 1. Keterkaitan Pertemuan dengan RPS OBE

Pertemuan 16 mendukung **CPMK116** dan `SUB-CPMK11601` melalui evaluasi, pengujian, dokumentasi, dan penjelasan keputusan desain dalam bentuk berkas project individual. Materi ini menggunakan hasil pembelajaran Pertemuan 12–15: implementasi class, CRUD, validation, exception handling, refactoring, testing, dan dokumentasi.

```mermaid
timeline
    title Tahapan Final Project OOP
    section Pengembangan
        Minggu 12 : Implementasi class dan service
        Minggu 13 : CRUD dan pengelolaan data
        Minggu 14 : Validation, debugging, dan refactoring
        Minggu 15 : Testing dan dokumentasi
    section UAS
        Minggu 16 : Evaluasi dan pengumpulan individual
```

---

## 2. Capaian Pembelajaran Pertemuan

Setelah menyelesaikan UAS ini, mahasiswa mampu:

| No. | Kemampuan | Indikator |
| :-: | --------- | --------- |
| 1 | Mengimplementasikan solusi OOP individual | Source code menunjukkan class, object, method, dan tanggung jawab yang sesuai kebutuhan |
| 2 | Menguji dan mengevaluasi aplikasi | Test case mencakup jalur berhasil dan kondisi gagal, disertai hasil aktual |
| 3 | Mendokumentasikan project | README menjelaskan tujuan, struktur, cara menjalankan program dan test, serta batasan |
| 4 | Menjelaskan keputusan desain secara tertulis | Dokumen project menghubungkan kebutuhan, desain, implementasi, dan hasil pengujian |

---

## 3. Konteks UAS: Menyerahkan Project yang Dapat Dievaluasi

Project yang dikumpulkan perlu dapat diperiksa dan dijalankan berdasarkan petunjuk tertulis. Source code, test, dan dokumentasi harus menunjukkan hubungan antara kebutuhan, rancangan OOP, implementasi, dan hasil pengujian.

Sebelum mengumpulkan, periksa:

1. apakah kebutuhan aplikasi dinyatakan dengan jelas;
2. apakah class dan method mempunyai tanggung jawab yang dapat dijelaskan;
3. apakah validation dan aturan bisnis diterapkan;
4. apakah test memeriksa hasil yang diharapkan;
5. apakah README memberikan instruksi yang cukup untuk menjalankan aplikasi dan test;
6. apakah batasan project dan bantuan AI dicatat dengan jujur.

---

## 4. Ruang Lingkup Final Project

Buat aplikasi sederhana berbasis **Object-Oriented Programming dengan Python 3** untuk menyelesaikan masalah pada bidang Sistem Informasi. Pilih satu tema yang dapat dikelola dengan object, misalnya:

- Sistem Peminjaman Ruang;
- Sistem Perpustakaan;
- Sistem Pengelolaan Inventaris;
- Sistem Pengajuan Surat;
- Sistem Pengelolaan Jadwal Kuliah;
- Sistem Pengelolaan Layanan Mahasiswa.

Project dikerjakan sendiri oleh setiap mahasiswa. Jika menggunakan tema yang sama dengan mahasiswa lain, implementasi, source code, test, dokumentasi, dan refleksi tetap harus merupakan pekerjaan individual.

### Persyaratan minimum

1. Minimal tiga class domain atau layanan dengan tanggung jawab yang jelas.
2. Object saling berinteraksi melalui method.
3. Tersedia operasi Create, Read, Update, dan Delete atau operasi pengelolaan data yang setara dengan kebutuhan tema.
4. Minimal tiga aturan validation, termasuk penanganan input tidak valid dan aturan bisnis yang ditolak.
5. Exception ditangani secara spesifik dan pesan kesalahan membantu memahami penyebab penolakan.
6. Minimal enam test case dan empat test otomatis menggunakan `unittest`.
7. Test mencakup jalur berhasil dan gagal.

---

## 5. Struktur Berkas yang Dikumpulkan

Kumpulkan satu folder atau repository project individual dengan struktur yang sesuai implementasi:

```text
project-individual/
├── README.md
├── aplikasi.py atau package aplikasi/
├── tests/
│   └── test_*.py
└── docs/
    ├── diagram-class.md
    └── test-case.md
```

Sertakan `requirements.txt` hanya jika project menggunakan dependency tambahan. Jika struktur berbeda dari contoh, jelaskan susunannya di README.

Berkas yang wajib dikumpulkan:

1. source code aplikasi;
2. test otomatis;
3. README berisi petunjuk penggunaan dan informasi project;
4. diagram class atau penjelasan struktur class;
5. tabel test case beserta hasil aktual;
6. refleksi pemahaman dan penggunaan AI, jika ada.

README harus mencantumkan nama mahasiswa sebagai penulis individual, tujuan aplikasi, pengguna sasaran, kebutuhan Python, cara menjalankan aplikasi dan test, fitur, struktur class atau module, batasan, referensi, dan penggunaan AI jika ada. Tidak perlu menyertakan slide, rekaman demo, atau pembagian kontribusi kelompok.

---

## 6. Kriteria Kualitas Project

| Aspek | Hal yang diperiksa |
| ----- | ------------------ |
| Kebutuhan | Masalah, pengguna sasaran, fitur, dan aturan bisnis dijelaskan |
| Desain OOP | Tanggung jawab class, attribute, method, dan relasi konsisten |
| Implementasi | Aplikasi dapat dijalankan dan perilakunya sesuai kebutuhan |
| Validation | Input dan kondisi yang melanggar aturan ditangani secara terarah |
| Testing | Test case memiliki expected result dan actual result |
| Dokumentasi | Instruksi menjalankan aplikasi dan test dapat diikuti |
| Integritas akademik | Kepemilikan pekerjaan dan bantuan AI dinyatakan secara jujur |

---

## 7. Bukti Testing dan Dokumentasi

Sertakan bukti yang dapat diperiksa dari berkas project:

- test case yang mencantumkan skenario, kondisi awal, input, expected result, actual result, dan status;
- source code test otomatis dan ringkasan hasil menjalankannya;
- contoh jalur berhasil dan kondisi gagal dalam test;
- README dengan instruksi yang telah dicoba;
- diagram class atau uraian struktur module;
- daftar batasan dan kemungkinan pengembangan.

Pastikan hasil aktual ditulis setelah test benar-benar dijalankan. Jika test gagal, jelaskan status dan penyebabnya; jangan mengklaim test lulus tanpa bukti.

---

## 8. Evaluasi Mandiri Sebelum Pengumpulan

Gunakan urutan pemeriksaan ini:

1. baca kembali kebutuhan dan aturan bisnis;
2. periksa kesesuaian diagram dengan source code;
3. jalankan aplikasi dari instruksi pada README;
4. jalankan seluruh test otomatis;
5. cocokkan expected result dan actual result pada tabel test case;
6. periksa nama file, struktur folder, dan kelengkapan berkas;
7. tulis batasan project serta penggunaan AI secara jujur.

Contoh checklist dapat dijalankan dari folder materi:

```bash
python3 ../code/pertemuan-16/project_checklist.py
```

---

## 9. Rubrik Penilaian UAS

| Komponen | Bobot | Indikator |
| --------- | :---: | --------- |
| Fungsionalitas aplikasi | 30% | Fitur berjalan sesuai kebutuhan yang ditulis |
| Penerapan OOP | 25% | Class, object, tanggung jawab, dan relasi digunakan secara tepat |
| Testing dan evaluasi | 20% | Test case dan test otomatis mencakup jalur berhasil dan gagal |
| Dokumentasi | 15% | Instruksi, struktur, batasan, dan referensi jelas serta konsisten |
| Refleksi dan integritas individual | 10% | Keputusan desain, pemahaman, dan bantuan AI dijelaskan secara jujur |
| **Total** | **100%** | |

Bobot pada tabel merupakan komposisi penilaian internal UAS. Nilai UAS ini berkontribusi **40%** terhadap nilai akhir mata kuliah. Penilaian didasarkan pada project yang dikumpulkan oleh masing-masing mahasiswa.

---

## 10. Studi Kasus Evaluasi Project

Sebuah aplikasi Sistem Peminjaman Ruang memiliki class `Ruang`, `Peminjaman`, dan `LayananPeminjaman`. Dalam project yang dikumpulkan, mahasiswa menjelaskan tanggung jawab class, melampirkan test perubahan status, serta menyertakan test bahwa pengajuan dengan kode ruang yang tidak tersedia ditolak.

Hal yang diperiksa:

```mermaid
flowchart TD
    A[README dan struktur project] --> B[Source code dan desain class]
    B --> C[Validation dan aturan bisnis]
    C --> D[Test case dan hasil aktual]
    D --> E[Konsistensi berkas yang dikumpulkan]
```

Jika fitur belum tersedia, mahasiswa mencatatnya sebagai batasan. Penilaian mengacu pada bukti di dalam berkas, bukan klaim yang tidak didukung implementasi atau hasil test.

---

## 11. Latihan Terbimbing

Gunakan checklist pengumpulan pada [`../code/pertemuan-16/project_checklist.py`](../code/pertemuan-16/project_checklist.py):

```bash
python3 ../code/pertemuan-16/project_checklist.py
```

Kemudian lengkapi scaffold pada [`../code/pertemuan-16/latihan_project_checklist.py`](../code/pertemuan-16/latihan_project_checklist.py):

```bash
python3 ../code/pertemuan-16/latihan_project_checklist.py
```

Saat berlatih, isi checklist dengan kebutuhan, test, dokumentasi, dan batasan project yang Anda kerjakan sendiri.

---

## 12. Aktivitas Individu

1. Tinjau struktur project yang akan dikumpulkan.
2. Hubungkan setiap fitur utama dengan class dan method terkait.
3. Periksa satu jalur berhasil dan satu kondisi gagal melalui test.
4. Cocokkan README, diagram, tabel test case, dan source code.
5. Perbaiki ketidaksesuaian sebelum pengumpulan.

---

## 13. Latihan Individu

1. Jelaskan tanggung jawab tiga class utama pada project Anda.
2. Pilih satu method dan uraikan input, proses, output, serta kondisi gagalnya.
3. Tunjukkan satu test yang membuktikan perubahan state object.
4. Tuliskan dua keterbatasan aplikasi dan alasan teknis untuk pengembangan berikutnya.
5. Catat bantuan AI yang digunakan dan cara Anda memverifikasi hasilnya.

---

## 14. Pemanfaatan AI sebagai Coding Assistant

**AI assistant (GitHub Copilot, ChatGPT, Claude, Gemini) boleh dipakai — dengan cara yang benar:**

**✅ Gunakan AI untuk:**

- Membantu memahami konsep OOP atau membaca pesan error.
- Meminta saran test case untuk kemudian Anda verifikasi.
- Memeriksa kejelasan README dan konsistensi istilah teknis.
- Membantu membandingkan alternatif implementasi beserta konsekuensinya.

**❌ Hindari penggunaan AI untuk:**

- Menyerahkan source code atau dokumentasi yang tidak Anda pahami.
- Mengklaim fitur atau hasil test yang belum ada atau belum dijalankan.
- Menyalin jawaban tanpa memeriksa kesesuaiannya dengan project.
- Memasukkan data pribadi atau source code sensitif ke dalam prompt.

**Etika di kelas ini:**

1. Anda wajib memahami dan menguji seluruh kode yang dikumpulkan.
2. Catat penggunaan AI pada komentar kode atau refleksi. Contoh:

   ```python
   # Bantuan: GitHub Copilot — penjelasan test untuk kondisi identifier tidak ditemukan.
   ```

3. Anda tetap bertanggung jawab atas keaslian, ketepatan, dan hasil project individual.

---

## 15. Soal UAS

Kerjakan project sesuai [Soal UAS Pertemuan 16](./02-Soal-UAS-Pertemuan-16.md). Setiap mahasiswa mengumpulkan satu project individual sesuai daftar berkas dan kriteria penilaian pada soal.

---

## 16. Asesmen dan Pengumpulan

| Komponen | Bentuk | Keterangan |
| --------- | ------ | ---------- |
| Produk aplikasi | Source code individual | Aplikasi OOP dapat dijalankan dan memiliki fitur utama |
| Desain | Diagram class atau dokumen | Menjelaskan tanggung jawab class dan relasi |
| Testing | Test case dan test otomatis | Menyertakan hasil aktual dari test |
| Dokumentasi | README dan refleksi | Instruksi, batasan, keputusan desain, serta penggunaan AI |

Pengumpulan dilakukan satu kali oleh setiap mahasiswa dalam format folder atau repository project. Pastikan seluruh berkas dapat dibuka dan instruksi menjalankan aplikasi serta test tersedia. Penilaian UAS berbobot **40%** dari nilai akhir mata kuliah.

Checklist sebelum mengumpulkan:

- [ ] Project merupakan pekerjaan individual dan identitas penulis dicantumkan.
- [ ] Source code dan README berada pada versi akhir yang sama.
- [ ] Program dapat dijalankan mengikuti instruksi README.
- [ ] Test utama sudah dijalankan dan hasil aktual dicatat.
- [ ] Diagram class atau penjelasan desain sesuai source code.
- [ ] Batasan aplikasi dan penggunaan AI dinyatakan secara jujur.
- [ ] Seluruh berkas wajib berada dalam folder atau repository yang dikumpulkan.

---

## 18. Referensi dan Kode Praktikum

Referensi:

- [Python Docs — Classes](https://docs.python.org/3/tutorial/classes.html)
- [Python Docs — unittest](https://docs.python.org/3/library/unittest.html)
- [Python Docs — Documentation](https://docs.python.org/3/tutorial/modules.html#packages)
- [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/)

Kode praktikum:

- [`../code/pertemuan-16/project_checklist.py`](../code/pertemuan-16/project_checklist.py) — contoh checklist pemeriksaan berkas project.
- [`../code/pertemuan-16/latihan_project_checklist.py`](../code/pertemuan-16/latihan_project_checklist.py) — scaffold latihan checklist pengumpulan.
- [`../code/pertemuan-16/contoh_project/`](../code/pertemuan-16/contoh_project/) — contoh struktur dan implementasi final project individual.

---

## 19. Refleksi Akhir dan Arah Lanjutan

Enam belas minggu membentuk tahapan pembelajaran OOP yang saling berkaitan. Minggu 1 sampai 7 membangun pemahaman tentang `class`, `object`, encapsulation, inheritance, polymorphism, abstraction, dan perbedaan pendekatan OOP dengan procedural. Minggu 8 mengukur pemahaman konsep dan penerapannya melalui UTS. Minggu 9 sampai 11 menerapkan konsep OOP untuk implementasi, analisis class, dan relasi antar-class. Minggu 12 sampai 15 mengembangkan mini project melalui CRUD, validation, exception handling, refactoring, testing, dan dokumentasi. Minggu 16 menutup tahapan tersebut dengan pengumpulan final project individual.

Kemampuan yang perlu dipertahankan adalah kebiasaan memeriksa alasan di balik setiap keputusan. Saat membagi tanggung jawab class, memilih penggunaan inheritance atau composition, menentukan validation, atau menyusun test, tanyakan masalah apa yang diselesaikan, mengapa pendekatan itu dipilih, dan apa konsekuensinya jika kebutuhan berubah. Sintaks dan pustaka Python dapat berkembang; pemahaman konsep serta kemampuan mengevaluasi keputusan membantu Anda beradaptasi.

Arah lanjutan yang dapat diambil setelah mata kuliah ini:

1. Memperdalam fitur Python seperti type annotation, package, dan pengelolaan dependency.
2. Meningkatkan pengujian unit dan integrasi, termasuk kasus batas serta interaksi antar-object.
3. Mempelajari penyimpanan persisten dan pola repository agar data tetap tersedia setelah program berhenti.
4. Menerapkan prinsip desain dan pola OOP untuk mengembangkan aplikasi yang lebih besar dan mudah dirawat.
5. Mengembangkan project ke antarmuka pengguna atau layanan API sambil menjaga pemisahan tanggung jawab.
