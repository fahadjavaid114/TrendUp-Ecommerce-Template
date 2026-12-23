(() => {
  const grid = document.querySelector("#product-grid");
  const controls = document.querySelector("#catalog-controls");
  const search = document.querySelector("#product-search");
  const sort = document.querySelector("#product-sort");
  const count = document.querySelector("#product-count");
  if (!grid || !controls || !search || !sort || !count) return;
  const original = Array.from(grid.children);
  function update() {
    const query = search.value.trim().toLowerCase();
    const cards = original.slice();
    if (sort.value === "low") cards.sort((a,b) => Number(a.dataset.price) - Number(b.dataset.price));
    if (sort.value === "high") cards.sort((a,b) => Number(b.dataset.price) - Number(a.dataset.price));
    if (sort.value === "name") cards.sort((a,b) => a.dataset.name.localeCompare(b.dataset.name));
    let visible = 0;
    for (const card of cards) {
      card.hidden = !card.dataset.name.includes(query);
      if (!card.hidden) visible++;
      grid.appendChild(card);
    }
    count.textContent = visible ? visible + " of " + original.length + " styles" : "No styles match your search.";
  }
  controls.hidden = false;
  search.addEventListener("input", update);
  sort.addEventListener("change", update);
  update();
})();
