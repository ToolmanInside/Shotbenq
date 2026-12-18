// Interactive recommender client-side logic.

const $ = (id) => document.getElementById(id);

function currentProgram() {
  const checked = document.querySelector('input[name="program"]:checked');
  return checked ? checked.value : PROGRAMS[0].id;
}

function currentQubits() {
  const checked = document.querySelector('input[name="qubits"]:checked');
  return checked ? parseInt(checked.value, 10) : QUBITS_BY_PROGRAM[currentProgram()][0];
}

function currentScenario() {
  const checked = document.querySelector('input[name="scenario"]:checked');
  return checked ? checked.value : 'Direct Sampling';
}

function currentCustomShots() {
  const raw = $('custom-shots').value.trim();
  if (!raw) return null;
  const val = parseInt(raw, 10);
  return Number.isFinite(val) && val > 0 ? val : null;
}

function renderQubitButtons(preferredQubit = null) {
  const progId = currentProgram();
  const prog = PROGRAMS.find((p) => p.id === progId);
  const options = QUBITS_BY_PROGRAM[progId];
  $('program-hint').innerHTML = `<strong>${prog.full_name}</strong> &middot; Evaluated qubits: <code>${options.join(', ')}</code>`;

  let target = preferredQubit;
  if (target === null || !options.includes(target)) {
    target = options.includes(8) ? 8 : options[0];
  }

  $('qubits-group').innerHTML = options.map((q) => `
    <input type="radio" class="btn-check" name="qubits" id="q-${q}" value="${q}" ${q === target ? 'checked' : ''}>
    <label class="btn btn-outline-primary btn-sm" for="q-${q}">${q}q</label>
  `).join('');

  document.querySelectorAll('input[name="qubits"]').forEach((r) =>
    r.addEventListener('change', runRecommendation)
  );
}

function renderCustomComparison(rec) {
  const cmp = rec.custom_comparison;
  if (!cmp) return '';
  const ok = cmp.sufficient_for_best;
  const cls = ok ? 'alert-success' : 'alert-warning';
  const icon = ok ? 'bi-check-circle-fill' : 'bi-exclamation-triangle-fill';
  const verdict = ok
    ? `meets or exceeds the best empirical budget (${cmp.ratio}x).`
    : `is below the best empirical budget (${cmp.ratio}x).`;
  return `
    <div class="alert ${cls} py-2 px-3 mb-3 small d-flex align-items-center gap-2">
      <i class="bi ${icon}"></i>
      <div>
        Planned budget <strong>${cmp.shots_pretty} shots</strong> ${verdict}
        (Recommended: <strong>${rec.best_shots_pretty}</strong>).
      </div>
    </div>`;
}

function renderApproachCard(title, subtitle, entry, decimals = 0) {
  if (!entry) {
    return `
      <div class="col-md-4">
        <div class="approach-card approach-invalid h-100">
          <div class="d-flex justify-content-between align-items-start mb-1">
            <span class="fw-semibold small">${title}</span>
            <span class="badge bg-secondary-subtle text-secondary">Invalid</span>
          </div>
          <div class="text-muted xsmall mb-2">${subtitle}</div>
          <div class="approach-shots text-muted">—</div>
          <div class="xsmall text-muted">No valid budget (FPR &gt; 10%)</div>
        </div>
      </div>`;
  }
  const tprText = decimals > 0 ? `${entry.tpr.toFixed(decimals)}%` : `${entry.tpr}%`;
  const bestCls = entry.is_best ? 'approach-best' : '';
  const bestBadge = entry.is_best
    ? '<span class="badge bg-primary">Best</span>'
    : '';
  return `
    <div class="col-md-4">
      <div class="approach-card ${bestCls} h-100">
        <div class="d-flex justify-content-between align-items-start mb-1">
          <span class="fw-semibold small">${title}</span>
          ${bestBadge}
        </div>
        <div class="text-muted xsmall mb-2">${subtitle}</div>
        <div class="approach-shots">${entry.shots_pretty} <span class="xsmall fw-normal text-muted">shots</span></div>
        <div class="small">TPR: <strong>${tprText}</strong></div>
      </div>
    </div>`;
}

function renderResult(rec) {
  const bestBadges = rec.best_methods_labels.map(
    (lbl) => `<span class="badge bg-primary me-1">${lbl}</span>`
  ).join('');

  const methodRows = rec.methods_detail.map((m) => `
    <tr class="${m.is_best ? 'cell-best' : ''}">
      <td>
        <span class="fw-semibold">${m.label}</span>
        ${m.is_best ? '<span class="badge bg-primary ms-1">Best</span>' : ''}
        <div class="xsmall text-muted">${m.full_name}</div>
      </td>
      <td class="text-end fw-semibold font-monospace">${m.shots_pretty}</td>
      <td class="text-end" style="width: 34%;">
        <div class="d-flex align-items-center justify-content-end gap-2">
          <div class="progress flex-grow-1" style="height: 6px; max-width: 110px;">
            <div class="progress-bar ${m.is_best ? 'bg-primary' : 'bg-secondary'}"
                 style="width: ${Math.min(100, m.tpr)}%"></div>
          </div>
          <span class="font-monospace small" style="min-width: 56px;">${m.tpr.toFixed(2)}%</span>
        </div>
      </td>
    </tr>
  `).join('');

  const rq3Section = rec.rq3_improved ? `
    <div class="card shadow-sm mt-3">
      <div class="card-body">
        <div class="d-flex justify-content-between align-items-center flex-wrap gap-2 mb-2">
          <h5 class="card-title mb-0">
            <i class="bi bi-wrench-adjustable text-primary me-1"></i>
            RQ3: Improved Baselines under Direct Sampling
          </h5>
          <span class="badge bg-light text-dark border">Table 9</span>
        </div>
        <p class="small text-muted mb-3">
          Improved Theoretical Estimation adds probability-based bin merging &amp; zero-probability handling;
          Improved Early Stopping increases the shot cap from 2,000 to 5,300.
        </p>
        <div class="row g-2">
          ${renderApproachCard('Empirical (G-test)', 'Baseline from RQ1', rec.rq3_improved.empirical, 2)}
          ${renderApproachCard('Theoretical (Improved)', 'Bin merging + zero-prob', rec.rq3_improved.theoretical, 2)}
          ${renderApproachCard('Early Stopping (Improved)', 'Shot cap = 5,300', rec.rq3_improved.early_stopping, 2)}
        </div>
      </div>
    </div>
  ` : '';

  return `
    <!-- RQ1 Card -->
    <div class="card shadow-sm mb-3">
      <div class="card-body">
        <div class="d-flex justify-content-between align-items-start flex-wrap gap-2 mb-3">
          <div>
            <h4 class="mb-0">${rec.program}-${rec.qubits} &middot; ${rec.scenario}</h4>
            <div class="small text-muted">${rec.program_full_name} (${rec.qubits} qubits)</div>
          </div>
          <span class="badge bg-success-subtle text-success border border-success-subtle">
            <i class="bi bi-check-circle-fill me-1"></i>Valid (FPR &le; 10%)
          </span>
        </div>

        ${renderCustomComparison(rec)}

        <div class="row g-3 mb-4">
          <div class="col-md-4">
            <div class="metric-card">
              <div class="big-num">${rec.best_shots_pretty}</div>
              <div class="lbl">Best Empirical Budget</div>
            </div>
          </div>
          <div class="col-md-4">
            <div class="metric-card">
              <div class="big-num">${rec.best_tpr.toFixed(2)}%</div>
              <div class="lbl">RQ1 Dev-Set TPR</div>
            </div>
          </div>
          <div class="col-md-4">
            <div class="metric-card">
              <div class="big-num-sm pt-1">${bestBadges}</div>
              <div class="lbl mt-2">Best Statistical Method(s)</div>
            </div>
          </div>
        </div>

        <h6 class="section-label mb-2">RQ1: All 5 Statistical Methods (18 Dev Mutants, R = 512)</h6>
        <div class="table-responsive">
          <table class="table table-sm align-middle mb-0">
            <thead class="table-light">
              <tr>
                <th>Statistical Method</th>
                <th class="text-end">Selected Shots</th>
                <th class="text-end">TPR (%)</th>
              </tr>
            </thead>
            <tbody>
              ${methodRows}
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- RQ2 Card -->
    <div class="card shadow-sm">
      <div class="card-body">
        <div class="d-flex justify-content-between align-items-center flex-wrap gap-2 mb-2">
          <h5 class="card-title mb-0">
            <i class="bi bi-bar-chart-steps text-primary me-1"></i>
            RQ2: Independent Test-Set Comparison (12 Held-Out Mutants)
          </h5>
          <span class="badge bg-light text-dark border">
            ${rec.scenario === 'Direct Sampling' ? 'Table 5' : (rec.scenario === 'Inverse Test' ? 'Table 6' : 'Table 7')}
          </span>
        </div>
        <p class="small text-muted mb-3">
          Compares Empirical Search (using <strong>${rec.rq2_empirical_method}</strong>),
          Theoretical Estimation, and Early Stopping (BSV) under <code>FPR &le; 10%</code>.
        </p>
        <div class="row g-2">
          ${renderApproachCard(`Empirical (${rec.rq2_empirical_method})`, 'Coarse-to-fine search', rec.rq2.empirical, 0)}
          ${renderApproachCard('Theoretical Estimation', 'Analytical formula', rec.rq2.theoretical, 0)}
          ${renderApproachCard('Early Stopping (BSV)', 'Sequential verification', rec.rq2.early_stopping, 0)}
        </div>
      </div>
    </div>

    ${rq3Section}
  `;
}

async function runRecommendation() {
  const btn = $('run-btn');
  btn.disabled = true;

  const body = {
    program: currentProgram(),
    qubits: currentQubits(),
    scenario: currentScenario(),
    shots: currentCustomShots(),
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
  } catch (e) {
    $('result-content').innerHTML = `
      <div class="alert alert-danger">Network error: ${e.message}</div>`;
  } finally {
    btn.disabled = false;
  }
}

// Event bindings
document.querySelectorAll('input[name="program"]').forEach((r) =>
  r.addEventListener('change', () => {
    const prevQ = currentQubits();
    renderQubitButtons(prevQ);
    runRecommendation();
  })
);

document.querySelectorAll('input[name="scenario"]').forEach((r) =>
  r.addEventListener('change', runRecommendation)
);

document.querySelectorAll('.quick-shot-btn').forEach((btn) =>
  btn.addEventListener('click', () => {
    $('custom-shots').value = btn.dataset.val;
    runRecommendation();
  })
);

$('clear-shots').addEventListener('click', () => {
  $('custom-shots').value = '';
  runRecommendation();
});

$('custom-shots').addEventListener('keydown', (e) => {
  if (e.key === 'Enter') {
    e.preventDefault();
    runRecommendation();
  }
});

$('run-btn').addEventListener('click', runRecommendation);

// Initial render
renderQubitButtons(8);
runRecommendation();
