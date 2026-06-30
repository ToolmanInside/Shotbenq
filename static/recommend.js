// Recommendation page client-side logic.

const $ = (id) => document.getElementById(id);

function currentDist() {
  return document.querySelector('input[name="dist"]:checked').value;
}

function formatShots(n) {
  if (n >= 1000000) return `${n / 1000000}M`;
  if (n >= 1000) return `${n / 1000}K`;
  return String(n);
}

function selectedQubits() {
  const options = QUBITS_BY_DIST[currentDist()];
  return options[parseInt($('qubits').value, 10)];
}

function selectedShots() {
  return SHOT_LEVELS[parseInt($('shots').value, 10)];
}

function renderTicks(el, labels) {
  el.innerHTML = labels.map((label) => `<span>${label}</span>`).join('');
}

function configureQubitSlider(preferredQubit = null) {
  const dist = currentDist();
  const options = QUBITS_BY_DIST[dist];
  const slider = $('qubits');
  const target = preferredQubit === null ? selectedQubits() : preferredQubit;
  const nextIndex = options.indexOf(target) >= 0
    ? options.indexOf(target)
    : options.reduce((bestIndex, q, index) => (
        Math.abs(q - target) < Math.abs(options[bestIndex] - target) ? index : bestIndex
      ), 0);

  slider.min = 0;
  slider.max = options.length - 1;
  slider.step = 1;
  slider.value = nextIndex;
  renderTicks($('qubits-ticks'), options);
}

function configureShotSlider() {
  const slider = $('shots');
  slider.min = 0;
  slider.max = SHOT_LEVELS.length - 1;
  slider.step = 1;
  renderTicks($('shots-ticks'), SHOT_LEVELS.map(formatShots));
}

function updateHints() {
  const dist = currentDist();
  const q = selectedQubits();
  const options = QUBITS_BY_DIST[dist];
  const benchAtQ = BENCHMARKS[dist]
    .filter((b) => b.qubits.includes(q))
    .map((b) => b.name)
    .join(', ');

  $('qubits-val').textContent = q;
  $('shots-val').textContent = formatShots(selectedShots());

  const note = `Evaluated qubit counts for ${dist}: <code>${options.join(', ')}</code>.`;
  const benchNote = benchAtQ ? ` Programs at q=${q}: <em>${benchAtQ}</em>.` : '';
  $('qubits-hint').innerHTML = note + benchNote;
}

document.querySelectorAll('input[name="dist"]').forEach((r) =>
  r.addEventListener('change', () => {
    configureQubitSlider(parseInt($('qubits-val').textContent, 10));
    updateHints();
  })
);
$('qubits').addEventListener('input', updateHints);
$('shots').addEventListener('input', updateHints);
configureQubitSlider();
configureShotSlider();
updateHints();

// === Run recommender ===

function renderMethodBadge(abbr, isUnique) {
  const cls = isUnique ? 'badge bg-warning text-dark' : 'badge bg-primary';
  return `<span class="${cls} me-1">${abbr}</span>`;
}

function renderShotComparison(rec) {
  if (!rec.selected_shots) return '';

  if (!rec.feasible) {
    return `<div class="alert alert-secondary mb-3">
      Selected budget: <strong>${rec.selected_shots_pretty}</strong>.
      This table cell has no recommended feasible budget in the evaluated range.
    </div>`;
  }

  const cls = rec.selected_shots_sufficient ? 'alert-info' : 'alert-danger';
  const text = rec.selected_shots_sufficient
    ? 'meets or exceeds the recommended minimum.'
    : 'is below the recommended minimum.';
  return `<div class="alert ${cls} mb-3">
    Selected budget: <strong>${rec.selected_shots_pretty}</strong>; recommended minimum:
    <strong>${rec.shots_pretty}</strong>. Your selected budget ${text}
  </div>`;
}

function renderResult(rec) {
  const feasibleBanner = rec.feasible
    ? `<div class="alert alert-success mb-3">
         <i class="bi bi-check-circle-fill"></i>
         Configuration found - both
         <code>Power >= 0.8</code> and <code>Stability >= 0.9</code> are satisfied.
       </div>`
    : `<div class="alert alert-warning mb-3">
         <i class="bi bi-exclamation-triangle-fill"></i>
         <strong>No configuration in the evaluated range</strong> satisfies both
         thresholds in this cell.
         The method below is the best-achievable at the largest tested budget.
         Consider using a different sampling scenario or scaling the program differently.
       </div>`;

  const methodBadges = rec.methods.map(
    (m) => renderMethodBadge(m, m === rec.unique_method)
  ).join('');
  const uniqueNote = rec.unique_method
    ? `<div class="small text-warning-emphasis mt-1">
         <i class="bi bi-star-fill"></i>
         ${rec.unique_method} is the <strong>only</strong> method that satisfies
         both thresholds at this budget.
       </div>`
    : (rec.methods.length > 1
        ? `<div class="small text-muted mt-1">
             Any of the listed methods can be used; all meet both thresholds at
             this budget.
           </div>`
        : '');

  const shotCell = rec.shots
    ? `<div class="big-num">${rec.shots_pretty}</div>
       <div class="lbl">minimum shot budget</div>`
    : `<div class="big-num text-muted">-</div>
       <div class="lbl">no feasible budget</div>`;

  const methodLines = rec.methods_full.map(
    (full, i) =>
      `<li><strong>${full}</strong> <small class="text-muted">(${rec.methods[i]})</small></li>`
  ).join('');

  return `
    ${feasibleBanner}
    ${renderShotComparison(rec)}
    <h4 class="mb-3">
      ${rec.distribution} - q=${rec.evaluated_qubits} - ${rec.scenario}
    </h4>

    <div class="row g-3 mb-4">
      <div class="col-md-4">
        <div class="metric-card">${shotCell}</div>
      </div>
      <div class="col-md-4">
        <div class="metric-card">
          <div class="big-num">${rec.power.toFixed(3)}</div>
          <div class="lbl">Power</div>
        </div>
      </div>
      <div class="col-md-4">
        <div class="metric-card">
          <div class="big-num">${rec.stability.toFixed(3)}</div>
          <div class="lbl">Stability</div>
        </div>
      </div>
    </div>

    <h5>Recommended statistical method(s)</h5>
    <div class="mb-2">${methodBadges}</div>
    <ul class="mb-2">${methodLines}</ul>
    ${uniqueNote}
  `;
}

async function runRecommendation() {
  const btn = $('run-btn');
  btn.disabled = true;
  btn.innerHTML = '<span class="spinner-border spinner-border-sm"></span> Looking up...';

  const body = {
    distribution: currentDist(),
    qubits: selectedQubits(),
    scenario: document.querySelector('input[name="scenario"]:checked').value,
    shots: selectedShots(),
  };

  try {
    const resp = await fetch('/api/recommend', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    const data = await resp.json();
    if (!resp.ok) {
      $('result-content').innerHTML = `
        <div class="alert alert-danger">
          <strong>Error:</strong> ${data.error || 'Unknown error.'}
        </div>`;
    } else {
      $('result-content').innerHTML = renderResult(data);
    }
    $('result-placeholder').style.display = 'none';
    $('result-content').style.display = 'block';
  } catch (e) {
    $('result-content').innerHTML = `
      <div class="alert alert-danger">Network error: ${e.message}</div>`;
    $('result-placeholder').style.display = 'none';
    $('result-content').style.display = 'block';
  } finally {
    btn.disabled = false;
    btn.innerHTML = '<i class="bi bi-magic"></i> Get recommendation';
  }
}

$('run-btn').addEventListener('click', runRecommendation);
