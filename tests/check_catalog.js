// Exercise the actual catalog script using a small DOM adapter.
const { readFileSync } = require('node:fs');
const { runInNewContext } = require('node:vm');
const assert = require('node:assert/strict');
const html = readFileSync('products.html', 'utf8');
const cards = [...html.matchAll(/data-price="(\d+)" data-name="([^"]+)"/g)].map(m => ({
  dataset: { price: m[1], name: m[2] },
  hidden: false
}));
function control(value) {
  return { value, events: {}, addEventListener(event, callback) { this.events[event] = callback; } };
}
const search = control('');
const sort = control('default');
const controls = { hidden: true };
const count = {};
const grid = {
  children: cards.slice(),
  appendChild(card) { this.children.splice(this.children.indexOf(card), 1); this.children.push(card); }
};
const elements = {'#product-grid': grid, '#catalog-controls': controls, '#product-search': search, '#product-sort': sort, '#product-count': count};
runInNewContext(readFileSync('catalog.js','utf8'), { document: {querySelector: selector => elements[selector]} });
const shown = () => grid.children.filter(c => !c.hidden);
const prices = () => grid.children.map(c => Number(c.dataset.price));
assert.equal(controls.hidden,false);
assert.equal(shown().length,8);
assert.equal(count.textContent,'8 of 8 styles');
search.value = ' ZIPPER '; search.events.input();
assert.equal(shown().length,3);
search.value = 'no-such-product'; search.events.input();
assert.equal(shown().length,0);
assert.equal(count.textContent,'No styles match your search.');
search.value = ''; search.events.input();
sort.value = 'low'; sort.events.change();
assert.deepEqual(prices(),[499,599,799,999,1299,1499,1699,7899]);
sort.value = 'high'; sort.events.change();
assert.deepEqual(prices(),[7899,1699,1499,1299,999,799,599,499]);
sort.value = 'name'; sort.events.change();
assert.deepEqual(grid.children.map(c=>c.dataset.name),grid.children.map(c=>c.dataset.name).sort());
sort.value = 'default'; sort.events.change();
assert.deepEqual(prices(),[7899,1299,999,1699,799,499,1499,599]);
console.log('Catalog script checks passed: search, zero results, all three sorts and original order.');
