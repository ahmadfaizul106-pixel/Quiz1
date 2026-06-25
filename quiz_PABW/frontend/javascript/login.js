async function login() {
  let email = document.getElementById("email").value;

  let password = document.getElementById("password").value;

  let response = await fetch("http://127.0.0.1:5000/login", {
    method: "POST",

    headers: {
      "Content-Type": "application/json",
    },

    body: JSON.stringify({
      email: email,
      password: password,
    }),
  });

  let data = await response.json();

  if (data.token) {
    localStorage.setItem("token", data.token);

    window.location.href = "dashboard.html";
  } else {
    alert("Login gagal");
  }
}
