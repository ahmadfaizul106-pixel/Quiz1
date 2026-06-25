async function loadRiwayat() {
  let token = localStorage.getItem("token");

  let response = await fetch("http://127.0.0.1:5000/riwayat", {
    headers: {
      Authorization: "Bearer " + token,
    },
  });

  let data = await response.json();

  let html = "";

  data.forEach((item) => {
    html += `

        <tr>

        <td>${item[0]}</td>
        <td>${item[1]}</td>
        <td>${item[2]}</td>
        <td>${item[3]}</td>

        </tr>

        `;
  });

  document.getElementById("riwayat").innerHTML = html;
}

loadRiwayat();
