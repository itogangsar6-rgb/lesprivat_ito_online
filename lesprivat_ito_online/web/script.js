const API = "https://lesprivat-ito.onrender.com/api"; // replace with your deployed API URL

async function loadTestimoni() {
  const res = await fetch(`${API}/testimoni`);
  const data = await res.json();
  const list = document.getElementById("testiList");
  list.innerHTML = "";
  data.forEach(t => {
    const li = document.createElement("li");
    li.innerHTML = `<strong>${t.nama}</strong> (${t.rating}/5): ${t.komentar}`;
    list.appendChild(li);
  });
}

document.getElementById("testiForm").addEventListener("submit", async e => {
  e.preventDefault();
  const nama = document.getElementById("nama").value;
  const rating = parseInt(document.getElementById("rating").value);
  const komentar = document.getElementById("komentar").value;
  await fetch(`${API}/testimoni`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ nama, rating, komentar })
  });
  e.target.reset();
  loadTestimoni();
});

loadTestimoni();