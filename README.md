# Shot Budget Recommender

Interactive Flask demonstration accompanying the paper **Empirical Search for
Shot Budget Selection in Quantum Software Testing**.

Reviewers and practitioners can explore empirically selected shot budgets across
25 benchmark quantum programs (2–10 qubits), 3 sampling scenarios, and 5
statistical methods (RQ1), compare empirical search against theoretical
estimation and Bayesian sequential early stopping on independent test mutants
(RQ2), and inspect improved baseline results under Direct Sampling (RQ3).

## Pages

| Route | What it does |
| --- | --- |
| `/` | Study overview, key metrics (25 programs, 750 mutants, 512 repetitions), and summary of RQ1–RQ3 findings. |
| `/recommend` | Interactive lookup by benchmark program, qubit count, and sampling scenario, with optional planned-budget comparison, 5-method RQ1 breakdown, and RQ2/RQ3 baseline comparisons. |
| `/table` | Tabbed reproduction of Tables 2–9 (RQ1 empirical budgets, RQ2 baseline comparison, RQ3 summary & Direct Sampling improvements) with scenario and program filters. |
| `/about` | Experimental design, Table 1 mutation operators, Algorithms 1–2 empirical search procedure, and RQ3 baseline improvements. |
| `/api/recommend` | JSON endpoint behind the interactive recommender (`POST`). |

## Study Coverage

- **Seed programs (25):** `Bell` (`2q`), `BV` (`4, 6, 8, 10q`), `GHZ` (`4, 6, 8, 10q`), `Grover` (`4, 6, 8, 10q`), `QFT` (`4, 6, 8, 10q`), `VQE` (`4, 6, 8, 10q`), `Random` (`4, 6, 8, 10q`)
- **Mutants (750):** 30 per seed program (18 development mutants for RQ1, 12 independent test mutants for RQ2/RQ3)
- **Sampling scenarios (3):** `Direct Sampling`, `Inverse Test`, `Swap Test`
- **Statistical methods (5, &alpha; = 0.05):** `Chi-square`, `G-test`, `JSD`, `K-S`, `Binomial`
- **Selection criterion:** Maximize True Positive Rate (TPR) while satisfying `FPR <= 10%` over `R = 512` independent repetitions (noise-free simulation), breaking ties by fewer shots.

## File layout

```text
Shotbenq/
|-- app.py              # Flask app and routes
|-- data.py             # Verified Tables 1-9 data and lookup helpers
|-- requirements.txt
|-- templates/
|   |-- base.html       # Navigation and footer
|   |-- index.html      # Study overview
|   |-- recommend.html  # Interactive recommender
|   |-- table.html      # Tabbed Tables 2-9 browser
|   `-- about.html      # Methodology
`-- static/
    |-- style.css
    `-- recommend.js
```

## Quick start

```bash
pip install -r requirements.txt
python app.py
# Open http://127.0.0.1:5000
```

## API example

```bash
curl -X POST http://127.0.0.1:5000/api/recommend \
  -H "Content-Type: application/json" \
  -d '{"program": "QFT", "qubits": 8, "scenario": "Direct Sampling", "shots": 10000}'
```

Response includes:
- `best_methods`, `best_shots`, `best_tpr` (RQ1)
- `methods_detail`: all 5 statistical methods with shots, TPR, and `is_best`
- `rq2`: Empirical Search vs. Theoretical Estimation vs. Early Stopping on the 12 test mutants
- `rq3_improved`: Improved Theoretical Estimation and Improved Early Stopping (when `scenario` is `"Direct Sampling"`)
- `custom_comparison`: sufficiency check against the optional `shots` input
