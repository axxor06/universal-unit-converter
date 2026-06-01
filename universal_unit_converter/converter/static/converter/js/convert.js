/* ═══════════════════════════════════════════════
   UUC — Converter Page Logic
═══════════════════════════════════════════════ */

const fromUnitEl  = document.getElementById('fromUnit');
const toUnitEl    = document.getElementById('toUnit');
const fromValueEl = document.getElementById('fromValue');
const resultEl    = document.getElementById('resultValue');
const formulaEl   = document.getElementById('resultFormula');
const swapBtn     = document.getElementById('swapBtn');
const copyBtn     = document.getElementById('copyBtn');
const refTableBody= document.getElementById('refTableBody');

let debounceTimer = null;
let lastResult    = '';

// ── Core convert ──
async function doConvert() {
  const from  = fromUnitEl.value;
  const to    = toUnitEl.value;
  const value = fromValueEl.value.trim();

  if (!value || value === '' || isNaN(parseFloat(value))) {
    resultEl.textContent = '—';
    formulaEl.textContent = '';
    return;
  }

  const params = new URLSearchParams({ category: CATEGORY, from_unit: from, to_unit: to, value });

  // Show loading
  resultEl.innerHTML = '<span class="loading-spinner"></span>';

  try {
    const resp = await fetch(`/api/convert/?${params}`);
    const data = await resp.json();

    if (data.error) {
      resultEl.textContent = 'Error';
      formulaEl.textContent = data.error;
      return;
    }

    const fromUnit = UNITS[from];
    const toUnit   = UNITS[to];

    lastResult = data.formatted;
    resultEl.textContent = data.formatted;
    formulaEl.textContent = `${value} ${fromUnit.symbol} = ${data.formatted} ${toUnit.symbol}`;

    // Flash animation
    const rd = document.getElementById('resultDisplay');
    rd.classList.remove('result-flash');
    void rd.offsetWidth;
    rd.classList.add('result-flash');

  } catch (e) {
    resultEl.textContent = 'Error';
    formulaEl.textContent = 'Network error. Check your connection.';
  }
}

function scheduleConvert() {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(doConvert, 180);
}

// ── Swap ──
swapBtn.addEventListener('click', () => {
  const fromVal  = fromUnitEl.value;
  const toVal    = toUnitEl.value;
  const inputVal = fromValueEl.value;
  const resVal   = lastResult.replace(/[,]/g, '');

  fromUnitEl.value = toVal;
  toUnitEl.value   = fromVal;

  if (resVal && resVal !== '—' && !isNaN(parseFloat(resVal))) {
    fromValueEl.value = resVal;
  }
  scheduleConvert();
});

// ── Copy ──
copyBtn.addEventListener('click', () => {
  if (!lastResult || lastResult === '—') return;
  navigator.clipboard.writeText(lastResult).then(() => {
    copyBtn.classList.add('copied');
    copyBtn.innerHTML = `
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"
           stroke-linecap="round" stroke-linejoin="round" width="14" height="14">
        <polyline points="20 6 9 17 4 12"/>
      </svg>
      Copied`;
    setTimeout(() => {
      copyBtn.classList.remove('copied');
      copyBtn.innerHTML = `
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
             stroke-linecap="round" stroke-linejoin="round" width="14" height="14">
          <rect width="14" height="14" x="8" y="8" rx="2"/>
          <path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>
        </svg>
        Copy`;
    }, 1800);
  });
});

// ── Quick Reference Table ──
async function buildRefTable() {
  const from  = fromUnitEl.value;
  const baseValue = parseFloat(fromValueEl.value) || 1;
  const unitKeys  = Object.keys(UNITS);

  refTableBody.innerHTML = '';

  const promises = unitKeys.map(async (toUnit) => {
    if (toUnit === from) return null;
    const params = new URLSearchParams({ category: CATEGORY, from_unit: from, to_unit: toUnit, value: baseValue });
    try {
      const resp = await fetch(`/api/convert/?${params}`);
      const data = await resp.json();
      if (data.error) return null;
      return { toUnit, data };
    } catch { return null; }
  });

  const results = await Promise.all(promises);

  results.filter(Boolean).forEach(({ toUnit, data }) => {
    const unit = UNITS[toUnit];
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td class="td-label">${unit.label}</td>
      <td class="td-symbol">${unit.symbol}</td>
      <td class="td-value">${data.formatted}</td>
    `;
    tr.addEventListener('click', () => {
      toUnitEl.value = toUnit;
      scheduleConvert();
    });
    tr.style.cursor = 'pointer';
    refTableBody.appendChild(tr);
  });
}

// ── Event listeners ──
fromValueEl.addEventListener('input', scheduleConvert);
fromUnitEl.addEventListener('change', () => { scheduleConvert(); buildRefTable(); });
toUnitEl.addEventListener('change', scheduleConvert);

// ── Keyboard shortcuts ──
document.addEventListener('keydown', (e) => {
  if (e.key === 'Tab' && e.shiftKey) {
    e.preventDefault();
    swapBtn.click();
  }
});

// ── Initial load ──
document.addEventListener('DOMContentLoaded', () => {
  // Add fade-in
  document.querySelector('.converter-card')?.classList.add('fade-in');
  document.querySelector('.ref-section')?.classList.add('fade-in');
  document.querySelector('.ref-section')?.style.setProperty('animation-delay', '0.1s');

  // Trigger initial conversion
  doConvert();

  // Build ref table after short delay
  setTimeout(buildRefTable, 300);

  // Currency: show update time
  if (IS_CURRENCY) {
    fetch('/api/currency-rates/')
      .then(r => r.json())
      .then(data => {
        const badge = document.getElementById('rateBadge');
        if (badge && data.rates) {
          badge.title = `${Object.keys(data.rates).length} currencies loaded`;
        }
      });
  }
});
