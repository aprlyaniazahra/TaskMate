
# Class untuk menyimpan data tugas
class Task:
    def __init__(self, nama, matkul, deadline, prioritas):
        self.nama = nama
        self.matkul = matkul
        self.deadline = deadline
        self.prioritas = prioritas
        self.selesai = False


# Fungsi untuk menambahkan tugas
def tambah_tugas(daftar_tugas, nama, matkul, deadline, prioritas):
    tugas_baru = Task(nama, matkul, deadline, prioritas)

    daftar_tugas.append(tugas_baru)

    return tugas_baru


# Pengujian program
if __name__ == "__main__":
    daftar_tugas = []

    tambah_tugas(
        daftar_tugas,
        "Mengerjakan DDP",
        "Dasar-Dasar Pemrograman",
        "30 November 2026",
        "Tinggi"
    )

    for tugas in daftar_tugas:
        print("Nama:", tugas.nama)
        print("Mata Kuliah:", tugas.matkul)
        print("Deadline:", tugas.deadline)
        print("Prioritas:", tugas.prioritas)
        print("Status selesai:", tugas.selesai)