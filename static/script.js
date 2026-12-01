
const alamatAPI = "/api/tugas";

// Mengambil dan menampilkan daftar tugas
async function tampilkanTugas() {
    const daftar = document.getElementById("daftar-tugas");

    try {
        const respons = await fetch(alamatAPI);
        const hasil = await respons.json();

        daftar.innerHTML = "";

        if (hasil.data.length === 0) {
            daftar.textContent = "Belum ada tugas.";
            return;
        }

        hasil.data.forEach(tugas => {
            const item = document.createElement("div");

            const judul = document.createElement("h3");
            judul.textContent = tugas.judul;

            const deskripsi = document.createElement("p");
            deskripsi.textContent = tugas.deskripsi || "-";

            const status = document.createElement("p");
            status.textContent = "Status: " + tugas.status;

            const tombolSelesai = document.createElement("button");
            tombolSelesai.textContent = "Tandai Selesai";
            tombolSelesai.disabled = tugas.status === "Selesai";

            tombolSelesai.onclick = () => ubahStatus(tugas.id);

            const tombolHapus = document.createElement("button");
            tombolHapus.textContent = "Hapus";
            tombolHapus.onclick = () => hapusTugas(tugas.id);

            item.append(judul, deskripsi, status, tombolSelesai, tombolHapus);
            daftar.appendChild(item);
        });

    } catch (error) {
        daftar.textContent = "Gagal mengambil daftar tugas.";
    }
}

// Menambahkan tugas
document.getElementById("form-tugas").addEventListener("submit", async function(event) {
    event.preventDefault();

    const judul = document.getElementById("judul").value;
    const deskripsi = document.getElementById("deskripsi").value;

    try {
        const respons = await fetch(alamatAPI, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ judul, deskripsi })
        });

        const hasil = await respons.json();

        if (!respons.ok) {
            alert(hasil.pesan);
            return;
        }

        this.reset();
        tampilkanTugas();

    } catch (error) {
        alert("Gagal menambahkan tugas.");
    }
});

// Mengubah status tugas
async function ubahStatus(id) {
    const respons = await fetch(`${alamatAPI}/${id}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ status: "Selesai" })
    });

    if (respons.ok) {
        tampilkanTugas();
    } else {
        alert("Gagal mengubah status tugas.");
    }
}

// Menghapus tugas
async function hapusTugas(id) {
    if (!confirm("Apakah Anda yakin ingin menghapus tugas ini?")) {
        return;
    }

    const respons = await fetch(`${alamatAPI}/${id}`, {
        method: "DELETE"
    });

    if (respons.ok) {
        tampilkanTugas();
    } else {
        alert("Gagal menghapus tugas.");
    }
}

// Menampilkan tugas saat halaman dibuka
tampilkanTugas();
