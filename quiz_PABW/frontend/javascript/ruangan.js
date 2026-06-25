async function loadRuangan() {
  let response = await fetch("http://127.0.0.1:5000/ruangan");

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

  document.getElementById("dataRuangan").innerHTML = html;
}

loadRuangan();
