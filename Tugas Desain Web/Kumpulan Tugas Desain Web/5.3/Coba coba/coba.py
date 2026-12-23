mahasiswa = [
{"nim": "K3521010", "nama": "Andi", "prodi": "PTIK"},
{"nim": "K3521011", "nama": "Siti", "prodi": "Informatika"}
]

mahasiswa.append({
"nim": "K3521012",
"nama": "Budi",
"prodi": "PTIK"
})

nim_hapus = "K3521012"
for m in mahasiswa:
    if m["nim"] == nim_hapus:
        mahasiswa.remove(m)
        print("Data berhasil dihapus!")
        break
else:
    print("Data tidak ditemukan.")