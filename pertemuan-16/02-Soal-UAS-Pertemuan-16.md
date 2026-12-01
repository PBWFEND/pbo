# Soal UAS Pertemuan 16 — Final Project OOP Individual

**Mata Kuliah:** USA-WP2360214 — Pemrograman Berorientasi Objek  
**Kode:** USA-WP2360214  
**Pertemuan:** 16  
**CPMK:** CPMK116  
**Bentuk:** Pengumpulan final project individual
**Bobot:** 40% dari nilai akhir mata kuliah

> **Penting:** Setiap mahasiswa mengerjakan dan mengumpulkan project sendiri. Penilaian dilakukan dari berkas yang diserahkan; tidak ada presentasi, demo, tanya jawab, atau pembagian tugas kelompok.

---

## A. Tema UAS

Buat aplikasi sederhana berbasis **Object-Oriented Programming dengan Python 3** untuk menyelesaikan masalah pada bidang Sistem Informasi. Pilih satu tema, misalnya:

- Sistem Peminjaman Ruang;
- Sistem Perpustakaan;
- Sistem Pengelolaan Inventaris;
- Sistem Pengajuan Surat;
- Sistem Pengelolaan Jadwal Kuliah;
- Sistem Pengelolaan Layanan Mahasiswa.

Tema lain dapat dipilih jika tetap sesuai dengan materi OOP. Jika beberapa mahasiswa memilih tema yang sama, source code, desain, test, dan dokumentasi setiap project tetap harus dikerjakan secara individual.

## B. Ketentuan Pengerjaan

1. Kerjakan project secara individual.
2. Cantumkan nama Anda sebagai penulis pada README.
3. Implementasikan kebutuhan dan desain yang dapat dibuktikan melalui source code.
4. Pastikan project dapat dijalankan mengikuti instruksi tertulis.
5. Catat penggunaan AI sebagai coding assistant jika digunakan.
6. Jangan menyertakan klaim fitur atau hasil test yang tidak didukung berkas project.

## C. Fitur Wajib

### 1. Class dan Object

- minimal tiga class domain atau layanan;
- attribute dan method dengan tanggung jawab jelas;
- interaksi object melalui method;
- nama class, function, dan variable mengikuti konvensi Python.

### 2. Pengelolaan Data

Implementasikan operasi Create, Read, Update, dan Delete atau operasi setara yang sesuai kebutuhan tema. Jelaskan aturan bisnis yang mengatur operasi tersebut.

### 3. Validation dan Exception Handling

- minimal tiga aturan validation;
- mencakup input tidak valid dan kondisi aturan bisnis yang ditolak;
- exception ditangani secara spesifik;
- pesan kesalahan membantu menjelaskan penyebab penolakan.

### 4. Testing

- minimal enam test case;
- minimal empat test otomatis menggunakan `unittest`;
- mencakup jalur berhasil dan gagal;
- tulis expected result dan actual result berdasarkan pengujian yang benar-benar dilakukan.

## D. Berkas yang Dikumpulkan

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

`requirements.txt` disertakan jika project menggunakan dependency tambahan. Jika struktur project berbeda, jelaskan di README.

Berkas wajib:

1. source code aplikasi;
2. test otomatis;
3. README;
4. diagram class atau penjelasan struktur class;
5. tabel minimal enam test case yang telah diisi;
6. refleksi keputusan desain, batasan project, dan penggunaan AI jika ada.

README wajib memuat nama mahasiswa, nama dan tujuan aplikasi, masalah dan pengguna sasaran, kebutuhan Python, cara menjalankan aplikasi dan test, fitur, struktur class atau module, batasan, referensi, dan catatan AI jika digunakan.

## E. Tugas 1 — Analisis Kebutuhan

Tuliskan dalam README atau dokumen project:

1. masalah yang ingin diselesaikan;
2. pengguna sasaran;
3. minimal tiga kebutuhan fungsional;
4. minimal dua aturan atau batasan bisnis;
5. batasan aplikasi yang belum ditangani.

Contoh kebutuhan:

- pengguna dapat menambahkan data ruang;
- pengguna dapat mencari pengajuan berdasarkan identifier;
- pengguna dapat memperbarui status pengajuan;
- sistem menolak penghapusan ruang yang masih digunakan.

## F. Tugas 2 — Perancangan OOP

Buat diagram class atau dokumen desain yang menjelaskan:

1. nama dan tanggung jawab setiap class;
2. attribute dan method utama setiap class;
3. relasi dan interaksi antar-class;
4. alasan teknis pembagian tanggung jawab.

Diagram harus sesuai dengan source code yang dikumpulkan.

## G. Tugas 3 — Implementasi Aplikasi

1. Gunakan Python 3.
2. Gunakan class dan object sebagai struktur utama.
3. Terapkan encapsulation atau validation pada data yang sesuai.
4. Gunakan service atau class pengelola untuk operasi yang melibatkan beberapa object.
5. Pisahkan kode aplikasi dan test.
6. Sediakan program utama atau instruksi eksekusi yang jelas.
7. Gunakan standard library Python kecuali dependency tambahan dijelaskan di README.

## H. Tugas 4 — Test Case dan Testing

Buat tabel minimal enam test case:

| ID | Skenario | Kondisi awal | Input | Expected result | Actual result | Status |
| -- | -------- | ------------ | ----- | --------------- | ------------- | ------ |
| TC-01 | Create berhasil | Collection kosong | Data valid | Data tersimpan | Diisi setelah test | Lulus/Gagal |

Test case sekurang-kurangnya mencakup:

- satu Create berhasil;
- satu Read atau pencarian;
- satu Update berhasil;
- satu Delete atau penolakan Delete;
- satu validation gagal;
- satu exception atau aturan bisnis gagal.

Jalankan test dengan perintah yang dicantumkan dalam README, misalnya:

```bash
python3 -m unittest discover -s tests -v
```

## I. Tugas 5 — Dokumentasi Project

Lengkapi README dan dokumen pendukung agar project dapat dievaluasi dari berkas yang dikumpulkan. Pastikan dokumentasi menjelaskan:

1. masalah dan pengguna sasaran;
2. fitur dan aturan bisnis;
3. struktur class atau module;
4. cara menjalankan aplikasi dan test;
5. hasil aktual pengujian;
6. batasan aplikasi dan rencana pengembangan;
7. penggunaan AI dan verifikasi yang dilakukan, jika ada.

## J. Template Penyelesaian

Gunakan [Template Penyelesaian UAS Pertemuan 16](./03-Template-Penyelesaian-UAS-Pertemuan-16.md) untuk merangkum kebutuhan, desain OOP, implementasi, hasil testing, dokumentasi, dan refleksi individual. Sertakan template yang telah dilengkapi dalam folder project.

## K. Rubrik Penilaian

| Komponen | Bobot | Kriteria |
| -------- | :---: | -------- |
| Fungsionalitas aplikasi | 30% | Fitur berjalan sesuai kebutuhan yang ditulis |
| Penerapan OOP | 25% | Class, object, attribute, method, dan relasi memiliki tanggung jawab jelas |
| Testing dan evaluasi | 20% | Test case lengkap dan test otomatis mencakup jalur berhasil serta gagal |
| Dokumentasi | 15% | README, struktur project, instruksi, dan batasan jelas serta konsisten |
| Refleksi dan integritas individual | 10% | Keputusan desain, pemahaman, dan bantuan AI dijelaskan secara jujur |
| **Total** | **100%** | |

Bobot pada tabel merupakan komposisi penilaian internal UAS. Nilai UAS ini berkontribusi **40%** terhadap nilai akhir mata kuliah. Penilaian didasarkan pada berkas yang dikumpulkan oleh masing-masing mahasiswa.

## L. Checklist Sebelum Pengumpulan

- [ ] Project dikerjakan secara individual dan nama penulis tercantum.
- [ ] Source code dapat dijalankan dari instruksi README.
- [ ] Minimal tiga class tersedia.
- [ ] Pengelolaan data dan aturan bisnis dijelaskan.
- [ ] Minimal tiga aturan validation tersedia.
- [ ] Exception handling digunakan secara spesifik.
- [ ] Minimal enam test case ditulis dengan hasil aktual.
- [ ] Minimal empat test otomatis dijalankan.
- [ ] Diagram class atau penjelasan desain sesuai source code.
- [ ] README berisi petunjuk menjalankan aplikasi dan test.
- [ ] Batasan project dan penggunaan AI dinyatakan dengan jujur.
- [ ] Semua berkas wajib dimasukkan dalam satu folder atau repository.

## M. Integritas Akademik

Setiap project harus mencerminkan pemahaman dan pekerjaan individual mahasiswa. Bantuan AI boleh digunakan sebagai coding assistant dan harus dicatat, tetapi tidak menggantikan pemahaman, pengujian, serta tanggung jawab mahasiswa terhadap source code dan dokumentasi yang dikumpulkan.
