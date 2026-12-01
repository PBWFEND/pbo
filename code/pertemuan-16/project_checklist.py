"""Contoh checklist pemeriksaan berkas final project individual."""


class ChecklistPengumpulan:
    """Menyimpan dan menampilkan status kelengkapan project."""

    def __init__(self, nama_project):
        if not nama_project:
            raise ValueError("Nama project wajib diisi")
        self.nama_project = nama_project
        self.__items = []  # Daftar privat untuk menyimpan item pemeriksaan.

    def tambah_item(self, deskripsi, selesai=False):
        if not deskripsi:
            raise ValueError("Deskripsi checklist wajib diisi")
        self.__items.append({"deskripsi": deskripsi, "selesai": selesai})

    def tandai_selesai(self, nomor):
        if nomor < 1 or nomor > len(self.__items):
            return False
        self.__items[nomor - 1]["selesai"] = True
        return True

    def semua_selesai(self):
        return bool(self.__items) and all(item["selesai"] for item in self.__items)

    def tampilkan(self):
        for nomor, item in enumerate(self.__items, start=1):
            status = "selesai" if item["selesai"] else "belum selesai"
            print(f"{nomor}. [{status}] {item['deskripsi']}")


# === Program utama ===
if __name__ == "__main__":
    checklist = ChecklistPengumpulan("Sistem Peminjaman Ruang")
    checklist.tambah_item("Project dan identitas penulis bersifat individual")
    checklist.tambah_item("Source code dan enam test case sudah diperiksa")
    checklist.tambah_item("README, diagram, dan refleksi sudah dilengkapi")

    checklist.tandai_selesai(2)
    checklist.tampilkan()
    print("Semua selesai:", checklist.semua_selesai())
