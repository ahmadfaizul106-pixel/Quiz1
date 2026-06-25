async function pinjam() {
  let token = localStorage.getItem("token");

  let ruangan_id = document.getElementById("ruangan_id").value;

  let tanggal = document.getElementById("tanggal").value;

  let response = await fetch("http://127.0.0.1:5000/peminjaman", {
    method: "POST",

    headers: {
      "Content-Type": "application/json",

      Authorization: "Bearer " + token,
    },

    body: JSON.stringify({
      ruangan_id: ruangan_id,

      tanggal_pinjam: tanggal,
    }),
  });

  let data = await response.json();

  alert(data.message);
}
