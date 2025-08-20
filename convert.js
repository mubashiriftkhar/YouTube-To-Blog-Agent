async function sendURL() {
  const url = document.getElementById("urlInput").value;
  const loader = document.getElementById("loader");
  const resultDiv = document.getElementById("result");
  
  loader.style.display = "block";
  resultDiv.innerHTML = "";

  try {
    const response = await fetch("http://localhost:8000/convert", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ query: url }),
    });

    if (!response.ok) throw new Error("Server error");

    const data = await response.json();

    // ⚠️ Directly inserting raw HTML:
    resultDiv.innerHTML = data.response;
  } catch (error) {
    resultDiv.innerText = "Error: " + error.message;
  } finally {
    loader.style.display = "none";
  }
}
