"""Scaffold latihan checklist pengumpulan final project individual."""


class ChecklistPengumpulan:
    """Class latihan untuk menyimpan checklist kelengkapan project."""

    def __init__(self, nama_project):
        # LATIHAN 1: Tolak nama project kosong dan siapkan list privat __items.
        pass

    def tambah_item(self, deskripsi, selesai=False):
        # LATIHAN 2: Tolak deskripsi kosong dan simpan item checklist.
        pass

    def tandai_selesai(self, nomor):
        # LATIHAN 3: Tandai item berdasarkan nomor mulai dari 1.
        # Kembalikan False jika nomor di luar daftar.
        pass

    def semua_selesai(self):
        # LATIHAN 4: Kembalikan True jika daftar tidak kosong dan semua item selesai.
        pass

    def tampilkan(self):
        # LATIHAN 5: Tampilkan nomor, status, dan deskripsi setiap item.
        pass

# === Program utama ===
if __name__ == "__main__":
    print("Lengkapi bagian bertanda LATIHAN untuk memeriksa berkas project.")
