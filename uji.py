from logika import hitung_ringkasan


class Task:  # tiruan untuk pengujian
    def __init__(self, selesai):
        self.selesai = selesai


assert hitung_ringkasan([]) == {"total": 0, "selesai": 0, "belum_selesai": 0}
assert hitung_ringkasan([Task(True), Task(False), Task(False)]) == {"total": 3, "selesai": 1, "belum_selesai": 2}
assert hitung_ringkasan([Task(True), Task(True)]) == {"total": 2, "selesai": 2, "belum_selesai": 0}
print("Semua uji lulus")