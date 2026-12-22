from datetime import date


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


# Fungsi untuk memvalidasi input tugas
def validasi_tugas(judul, mata_kuliah="", deadline=None, prioritas="Sedang"):
    """
    Memvalidasi input tugas sebelum ditambahkan ke dalam daftar tugas.
    Mengembalikan tuple: (status_valid: bool, daftar_error: list[str])
    """
    errors = []

    if not judul or not str(judul).strip():
        errors.append("Judul tugas tidak boleh kosong.")
    elif len(str(judul).strip()) < 3:
        errors.append("Judul tugas minimal terdiri dari 3 karakter.")

    if deadline is not None and isinstance(deadline, date):
        if deadline < date.today():
            errors.append("Tenggat waktu (deadline) tidak boleh tanggal yang sudah lewat.")

    prioritas_valid = ["Rendah", "Sedang", "Tinggi"]
    if prioritas not in prioritas_valid:
        errors.append(f"Prioritas harus salah satu dari: {', '.join(prioritas_valid)}.")

    return len(errors) == 0, errors


# Fungsi untuk menghitung ringkasan tugas
def hitung_ringkasan(daftar_tugas):
    """Menghitung jumlah seluruh, selesai, dan belum selesai."""
    total = len(daftar_tugas)
    selesai = 0

    for tugas in daftar_tugas:
        if tugas.selesai:
            selesai += 1

    belum_selesai = total - selesai

    return {
        "total": total,
        "selesai": selesai,
        "belum_selesai": belum_selesai,
    }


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
    print(hitung_ringkasan(daftar_tugas))