async function distill() {
  const context = document.getElementById("input").value;
  const res = await fetch("http://127.0.0.1:5000/distill", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ context })
  });
  const data = await res.json();
  document.getElementById("output").textContent = JSON.stringify(data, null, 2);
}
