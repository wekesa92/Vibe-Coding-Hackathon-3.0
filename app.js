async function generate() {
  const notes = document.getElementById("notes").value;

  let res = await fetch("http://localhost:5000/generate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ notes })
  });

  let data = await res.json();
  document.getElementById("flashcards").innerHTML = "";

  data.forEach((q, i) => {
    let card = `
      <div class="flashcard">
        <div class="card-inner">
          <div class="card-front">${q.question || "Q" + (i+1)}</div>
          <div class="card-back">${q.answer || "Answer"}</div>
        </div>
      </div>`;
    document.getElementById("flashcards").innerHTML += card;
  });
}
