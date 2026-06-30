# Shot Budget Recommender

Interactive Flask demonstration for the paper **How Many Shots Are Enough? An
Empirical Study of Oracle Configuration Selection in Quantum Program Testing**.
Reviewers can quickly look up the recommended statistical method and minimum
shot budget for combinations of output distribution pattern, qubit count, and
sampling scenario from Table III.

## Pages

| Route | What it does |
| --- | --- |
| `/` | Paper overview, key numbers, links into the demo. |
| `/recommend` | Interactive picker. Choose distribution, qubits, scenario, and one evaluated shot budget to compare against the recommendation. |
| `/table` | Full reproduction of Table III, with filters by distribution, scenario, and feasibility. |
| `/about` | Methodology, criteria, distribution patterns, and evaluated budgets. |
| `/api/recommend` | JSON endpoint behind the picker (POST). |

## Experiment-aligned controls

The recommender only allows values that appear in the paper's experiment:

- Concentrated qubits: `2, 3, 5, 8, 10`
- Dispersed qubits: `4, 6, 8, 10`
- Shot budgets: `100, 500, 1K, 5K, 10K, 50K, 100K, 500K, 1M`

The thresholds used by Table III are `Power >= 0.8` and `Stability >= 0.9`.

## File layout

```text
shot_budget_demo/
|-- app.py              # Flask app and routes
|-- data.py             # Table III parsed into a lookup dict
|-- requirements.txt
|-- templates/
|   |-- base.html       # Nav and footer
|   |-- index.html      # Overview
|   |-- recommend.html  # Interactive picker
|   |-- table.html      # Full table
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
  -H 'Content-Type: application/json' \
  -d '{"distribution": "Concentrated", "qubits": 5, "scenario": "Direct Sampling", "shots": 1000}'
```

Response:

```json
{
  "distribution": "Concentrated",
  "evaluated_qubits": 5,
  "feasible": true,
  "methods": ["Chi2", "G", "JSD", "KS"],
  "methods_full": ["Chi-square", "G-test", "Jensen-Shannon Divergence", "Kolmogorov-Smirnov"],
  "power": 0.911,
  "qubit_adjusted": false,
  "requested_qubits": 5,
  "scenario": "Direct Sampling",
  "selected_shots": 1000,
  "selected_shots_pretty": "1K",
  "selected_shots_sufficient": true,
  "shots": 1000,
  "shots_pretty": "1K",
  "stability": 0.91,
  "unique_method": null
}
```

## Notes for reviewers

- Cells marked with `-` have no feasible configuration in the evaluated range.
  The page shows the best-achievable Power/Stability at the largest verifiable
  shot budget.
- High-noise results are excluded from the recommendation table; see the
  methodology page for details.
