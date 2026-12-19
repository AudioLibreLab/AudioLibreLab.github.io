// Site search: the index is loaded the first time the window opens.
(() => {
  const button = document.querySelector(".search-open");
  const dialog = document.getElementById("search");
  if (!button || !dialog || !dialog.showModal) return;
  const input = dialog.querySelector("input");
  const list = dialog.querySelector("ul");
  const status = dialog.querySelector("[role=status]");
  let pages;

  // "Bb" finds "B♭", "theorie" finds "théorie". Keeps the length, so positions match the text.
  const plain = (s) => [...s].map((c) => ({ "♭": "b", "♯": "#" })[c] ||
    (c.normalize("NFD")[0].toLowerCase() + c.slice(1)).slice(0, c.length)).join("");

  async function open() {
    if (!dialog.open) dialog.showModal();
    input.select();
    if (pages) return;
    try {
      const answer = await fetch(dialog.dataset.index);
      if (!answer.ok) throw new Error(answer.status);
      pages = (await answer.json()).map((p) => ({ ...p, t: plain(p.title), x: plain(p.text) }));
      show();
    } catch {
      status.textContent = "Search is not available right now.";
    }
  }

  function show() {
    list.replaceChildren();
    const words = plain(input.value).split(/\s+/).filter(Boolean);
    if (!pages || !words.length) { status.textContent = ""; return; }
    const score = (p) => words.reduce((n, w) => n + (p.t.includes(w) ? 10 : 0), 0);
    const hits = pages
      .filter((p) => words.every((w) => p.t.includes(w) || p.x.includes(w)))
      .sort((a, b) => score(b) - score(a))
      .slice(0, 8);
    status.textContent = hits.length ? "" : "Nothing found. Try another word.";
    for (const p of hits) {
      const link = document.createElement("a");
      link.href = p.url;
      const title = document.createElement("strong");
      title.textContent = p.title;
      const kind = document.createElement("small");
      kind.textContent = p.kind;
      const extract = document.createElement("span");
      const at = Math.max(0, p.x.indexOf(words.find((w) => p.x.includes(w)) ?? words[0]));
      const from = at < 40 ? 0 : p.text.lastIndexOf(" ", at - 30) + 1;
      extract.textContent = (from ? "… " : "") + p.text.slice(from, from + 120).replace(/\s\S*$/, "") + " …";
      link.append(title, kind, extract);
      const item = document.createElement("li");
      item.append(link);
      list.append(item);
    }
  }

  button.hidden = false;
  button.addEventListener("click", open);
  input.addEventListener("input", show);
  dialog.querySelector("form").addEventListener("submit", (e) => {
    e.preventDefault();
    list.querySelector("a")?.click();
  });
  list.addEventListener("click", (e) => { if (e.target.closest("a")) dialog.close(); });
  dialog.addEventListener("click", (e) => { if (e.target === dialog) dialog.close(); });
  document.addEventListener("keydown", (e) => {
    if (e.key !== "/" || e.ctrlKey || e.metaKey || e.altKey || e.target.closest("input, textarea")) return;
    e.preventDefault();
    open();
  });
})();
