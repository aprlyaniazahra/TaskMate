from datetime import date
import streamlit as st
from logika import tambah_tugas, validasi_tugas, hitung_ringkasan

# Pengaturan halaman
st.set_page_config(
    page_title="TaskMate",
    page_icon="📝",
    layout="centered"
)

# Mengatur tampilan TaskMate
st.markdown("""
    <style>
    .stApp {
        background-color: #F5F3FF;
    }
    h1 {
        color: #6C63A8;
        text-align: center;
    }
    h2, h3 {
        color: #7770A8;
    }
    .stButton > button {
        background-color: #A99BEA;
        color: white;
        border-radius: 10px;
        border: none;
    }
    .stButton > button:hover {
        background-color: #8979D1;
        color: white;
        border: none;
    }
    </style>
""", unsafe_allow_html=True)


def tampilkan_form_tugas():
    """Menampilkan formulir tambah tugas baru."""
    st.header("📝 Tambahkan Tugas Baru")
    st.write("Jangan lupa catat tugas kuliahmu di sini!")

    with st.form("form_tugas", clear_on_submit=True):
        nama = st.text_input("Nama Tugas")
        matkul = st.text_input("Mata Kuliah")
        col_d, col_p = st.columns(2)
        with col_d:
            deadline = st.date_input("Deadline")
        with col_p:
            prioritas = st.selectbox("Prioritas", ["Rendah", "Sedang", "Tinggi"])

        tombol = st.form_submit_button("Tambah Tugas")
        if tombol:
            valid, errors = validasi_tugas(nama, matkul, deadline, prioritas)
            if valid:
                tambah_tugas(
                    st.session_state.daftar_tugas,
                    nama,
                    matkul,
                    deadline.isoformat(),
                    prioritas
                )
                st.toast("Tugas baru berhasil ditambahkan! 🎉")
                st.rerun()
            else:
                for pesan_error in errors:
                    st.warning(pesan_error)


# Judul aplikasi
st.title("📝 TaskMate")
st.subheader("Your Personal Task Manager ✨")
st.caption("Kelola tugas kuliah dengan lebih mudah dan teratur.")

# Menyimpan daftar tugas
if "daftar_tugas" not in st.session_state:
    st.session_state.daftar_tugas = []

# Ringkasan tugas + Progress Bar (menggunakan hitung_ringkasan)
ringkasan = hitung_ringkasan(st.session_state.daftar_tugas)
total_tugas = ringkasan["total"]
tugas_selesai = ringkasan["selesai"]
tugas_belum_selesai = ringkasan["belum_selesai"]

kolom1, kolom2, kolom3 = st.columns(3)
with kolom1:
    st.metric("Total Tugas", total_tugas)
with kolom2:
    st.metric("Sudah Selesai", tugas_selesai)
with kolom3:
    st.metric("Belum Selesai", tugas_belum_selesai)

if total_tugas > 0:
    persentase = tugas_selesai / total_tugas
    st.progress(persentase, text=f"Progres selesai: {int(persentase * 100)}%")

st.divider()

# Form tambah tugas
tampilkan_form_tugas()

# Menampilkan daftar tugas
st.divider()
st.header("📚 Daftar Tugas")
st.caption("Lihat dan kelola semua tugas kuliahmu di sini.")

# Pencarian & filter sejajar
col_cari, col_prio, col_stat = st.columns([2, 1, 1])
with col_cari:
    kata_kunci = st.text_input("🔍 Cari Tugas", placeholder="Nama atau matkul...")
with col_prio:
    filter_prioritas = st.selectbox("Filter Prioritas", ["Semua", "Rendah", "Sedang", "Tinggi"])
with col_stat:
    status_filter = st.selectbox("Filter Status", ["Semua", "Belum Selesai", "Sudah Selesai"])

tugas_ditemukan = [
    (i, tugas)
    for i, tugas in enumerate(st.session_state.daftar_tugas)
    if (
        kata_kunci.lower() in tugas.nama.lower()
        or kata_kunci.lower() in tugas.matkul.lower()
    )
    and (filter_prioritas == "Semua" or tugas.prioritas == filter_prioritas)
    and (
        status_filter == "Semua"
        or (status_filter == "Sudah Selesai" and tugas.selesai)
        or (status_filter == "Belum Selesai" and not tugas.selesai)
    )
]

if not tugas_ditemukan:
    st.info("Belum ada tugas yang sesuai.")

# Ikon warna prioritas
ikon_prioritas = {"Tinggi": "🔴", "Sedang": "🟡", "Rendah": "🟢"}

for i, tugas in tugas_ditemukan:
    # Hitung mundur deadline
    tgl_deadline = date.fromisoformat(tugas.deadline)
    sisa_hari = (tgl_deadline - date.today()).days

    if tugas.selesai:
        info_deadline = "✅ Selesai"
    elif sisa_hari < 0:
        info_deadline = f"⚠️ Telat {abs(sisa_hari)} hari!"
    elif sisa_hari == 0:
        info_deadline = "🚨 Deadline Hari Ini!"
    elif sisa_hari == 1:
        info_deadline = "🔥 Deadline Besok!"
    else:
        info_deadline = f"⏳ {sisa_hari} hari lagi"

    with st.container(border=True):
        st.markdown(f"**{tugas.nama}** — *{tugas.matkul}*")
        st.caption(
            f"Deadline: {tugas.deadline} ({info_deadline}) | "
            f"Prioritas: {ikon_prioritas.get(tugas.prioritas, '')} {tugas.prioritas}"
        )

        col_cb, col_ed, col_del = st.columns([2, 1, 1])
        with col_cb:
            status_sebelum = tugas.selesai
            status_baru = st.checkbox("Tandai selesai", value=tugas.selesai, key=f"selesai_{i}")
            if status_baru != status_sebelum:
                tugas.selesai = status_baru
                if tugas.selesai:
                    st.toast(f"Mantap! '{tugas.nama}' selesai 🎉")
                    if all(t.selesai for t in st.session_state.daftar_tugas):
                        st.balloons()
                st.rerun()

        with col_ed:
            if st.button("✏️ Edit", key=f"edit_{i}"):
                st.session_state[f"edit_mode_{i}"] = True
                st.rerun()

        with col_del:
            if st.button("🗑️ Hapus", key=f"hapus_{i}"):
                st.session_state.pop(f"edit_mode_{i}", None)
                st.session_state.daftar_tugas.pop(i)
                st.rerun()

        if st.session_state.get(f"edit_mode_{i}", False):
            with st.form(key=f"form_edit_{i}"):
                nama_baru = st.text_input("Nama Tugas", value=tugas.nama)
                matkul_baru = st.text_input("Mata Kuliah", value=tugas.matkul)
                deadline_baru = st.date_input("Deadline", value=tgl_deadline)
                prioritas_baru = st.selectbox(
                    "Prioritas",
                    ["Tinggi", "Sedang", "Rendah"],
                    index=["Tinggi", "Sedang", "Rendah"].index(tugas.prioritas)
                )
                if st.form_submit_button("Simpan Perubahan"):
                    if nama_baru and matkul_baru:
                        tugas.nama = nama_baru
                        tugas.matkul = matkul_baru
                        tugas.deadline = deadline_baru.isoformat()
                        tugas.prioritas = prioritas_baru
                        st.session_state[f"edit_mode_{i}"] = False
                        st.toast("Tugas berhasil diperbarui! ✨")
                        st.rerun()
                    else:
                        st.warning("Semua kolom harus diisi.")