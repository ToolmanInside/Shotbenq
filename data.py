"""Recommendation table data extracted from Table III of the paper.

Each entry corresponds to a (distribution, qubit, scenario) cell and lists the
statistical methods that satisfy both Power >= 0.8 and Stability >= 0.9 at the
minimum evaluated shot budget, along with the reported Power/Stability values.

`shots = None` denotes a dagger cell: no configuration up to the largest
verifiable shot budget satisfied both thresholds. In such cases, `methods`
reports the best-achievable method at the largest tested budget.
"""

# Method abbreviations -> full names
METHOD_NAMES = {
    "Chi2": "Chi-square",
    "G": "G-test",
    "JSD": "Jensen-Shannon Divergence",
    "KS": "Kolmogorov-Smirnov",
    "Bin": "Binomial",
}

# All five methods shortcut
ALL_METHODS = ["Chi2", "G", "JSD", "KS", "Bin"]

# Distribution patterns
DISTRIBUTIONS = ["Concentrated", "Dispersed"]

# Qubit counts evaluated in Table III
QUBITS = {
    "Concentrated": [2, 3, 5, 8, 10],
    "Dispersed": [4, 6, 8, 10],
}

# Sampling scenarios
SCENARIOS = ["Direct Sampling", "Inverse Test", "Swap Test"]

# Benchmark circuits by distribution pattern (Table I)
BENCHMARKS = {
    "Concentrated": [
        {"name": "BellState", "qubits": [2]},
        {"name": "GHZ", "qubits": [3, 5, 8, 10]},
        {"name": "Bernstein-Vazirani", "qubits": [5, 8, 10]},
        {"name": "Grover", "qubits": [3, 5, 8, 10]},
    ],
    "Dispersed": [
        {"name": "QFT", "qubits": [4, 6, 8, 10]},
        {"name": "VQE", "qubits": [4, 8, 10]},
        {"name": "Random", "qubits": [4, 6, 8, 10]},
    ],
}

# Shot budget levels evaluated
SHOT_LEVELS = [100, 500, 1_000, 5_000, 10_000, 50_000, 100_000, 500_000, 1_000_000]

# Recommendation table (Table III).
# Structure: { (distribution, qubits, scenario): {methods, shots, power, stability, unique_method} }
# `unique_method` marks methods that are the only feasible choice at that budget.
RECOMMENDATIONS = {
    # ===== Concentrated =====
    ("Concentrated", 2, "Direct Sampling"):
        {"methods": ["Chi2", "G", "JSD", "KS"], "shots": 100, "power": 1.000, "stability": 1.000},
    ("Concentrated", 2, "Inverse Test"):
        {"methods": ["JSD"], "shots": 5_000, "power": 0.992, "stability": 0.992, "unique_method": "JSD"},
    ("Concentrated", 2, "Swap Test"):
        {"methods": ALL_METHODS, "shots": 100, "power": 1.000, "stability": 1.000},

    ("Concentrated", 3, "Direct Sampling"):
        {"methods": ["Chi2", "G", "JSD", "KS"], "shots": 1_000, "power": 0.920, "stability": 0.917},
    ("Concentrated", 3, "Inverse Test"):
        {"methods": ["Chi2", "G", "JSD", "KS"], "shots": 1_000, "power": 0.870, "stability": 0.908},
    ("Concentrated", 3, "Swap Test"):
        {"methods": ["KS"], "shots": 500, "power": 0.904, "stability": 0.901, "unique_method": "KS"},

    ("Concentrated", 5, "Direct Sampling"):
        {"methods": ["Chi2", "G", "JSD", "KS"], "shots": 1_000, "power": 0.911, "stability": 0.910},
    ("Concentrated", 5, "Inverse Test"):
        {"methods": ["KS"], "shots": 10_000, "power": 0.836, "stability": 0.906, "unique_method": "KS"},
    ("Concentrated", 5, "Swap Test"):
        {"methods": ["Chi2", "G", "KS", "Bin"], "shots": 100_000, "power": 0.848, "stability": 0.901},

    ("Concentrated", 8, "Direct Sampling"):
        {"methods": ["KS"], "shots": 1_000, "power": 0.806, "stability": 0.915, "unique_method": "KS"},
    ("Concentrated", 8, "Inverse Test"):
        {"methods": ["JSD"], "shots": None, "power": 0.744, "stability": 0.986, "dagger": True},
    ("Concentrated", 8, "Swap Test"):
        {"methods": ALL_METHODS, "shots": 500_000, "power": 0.805, "stability": 0.993},

    ("Concentrated", 10, "Direct Sampling"):
        {"methods": ["Chi2", "G", "JSD"], "shots": 50_000, "power": 0.928, "stability": 0.928},
    ("Concentrated", 10, "Inverse Test"):
        {"methods": ["Chi2", "G", "JSD"], "shots": 50_000, "power": 0.816, "stability": 0.917},
    ("Concentrated", 10, "Swap Test"):
        {"methods": ALL_METHODS, "shots": 500_000, "power": 0.804, "stability": 0.994},

    # ===== Dispersed =====
    ("Dispersed", 4, "Direct Sampling"):
        {"methods": ["Chi2", "G", "JSD"], "shots": 10_000, "power": 0.923, "stability": 0.923},
    ("Dispersed", 4, "Inverse Test"):
        {"methods": ["Bin"], "shots": 50_000, "power": 0.837, "stability": 0.911, "unique_method": "Bin"},
    ("Dispersed", 4, "Swap Test"):
        {"methods": ALL_METHODS, "shots": 500_000, "power": 0.862, "stability": 0.967},

    ("Dispersed", 6, "Direct Sampling"):
        {"methods": ["G"], "shots": None, "power": 0.630, "stability": 0.899, "dagger": True},
    ("Dispersed", 6, "Inverse Test"):
        {"methods": ["JSD"], "shots": None, "power": 0.573, "stability": 0.984, "dagger": True},
    ("Dispersed", 6, "Swap Test"):
        {"methods": ALL_METHODS, "shots": None, "power": 0.570, "stability": 0.985, "dagger": True},

    ("Dispersed", 8, "Direct Sampling"):
        {"methods": ["Chi2", "G", "JSD"], "shots": 500_000, "power": 0.808, "stability": 0.989},
    ("Dispersed", 8, "Inverse Test"):
        {"methods": ["Chi2"], "shots": None, "power": 0.783, "stability": 0.978, "dagger": True},
    ("Dispersed", 8, "Swap Test"):
        {"methods": ["KS"], "shots": None, "power": 0.769, "stability": 0.993, "dagger": True},

    ("Dispersed", 10, "Direct Sampling"):
        {"methods": ["Chi2", "G", "JSD"], "shots": 50_000, "power": 0.911, "stability": 0.911},
    ("Dispersed", 10, "Inverse Test"):
        {"methods": ["Chi2", "G", "JSD"], "shots": 50_000, "power": 0.908, "stability": 0.920},
    ("Dispersed", 10, "Swap Test"):
        {"methods": ["KS"], "shots": None, "power": 0.780, "stability": 0.997, "dagger": True},
}


def format_shots(n):
    """Pretty-print shot budgets: 100, 500, 1K, 5K, ..., 1M."""
    if n is None:
        return "-"
    if n >= 1_000_000:
        return f"{n // 1_000_000}M"
    if n >= 1_000:
        return f"{n // 1_000}K"
    return str(n)


def closest_qubit(distribution, q):
    """Round the user-provided qubit count to the closest evaluated value."""
    options = QUBITS[distribution]
    return min(options, key=lambda x: (abs(x - q), x))


def lookup(distribution, qubits, scenario, selected_shots=None):
    """Return the recommendation entry for a given (distribution, qubits, scenario)."""
    if distribution not in QUBITS:
        return None

    q_evaluated = qubits if qubits in QUBITS[distribution] else closest_qubit(distribution, qubits)
    key = (distribution, q_evaluated, scenario)
    rec = RECOMMENDATIONS.get(key)
    if rec is None:
        return None

    methods_full = [METHOD_NAMES[m] for m in rec["methods"]]
    selected_shots_pretty = format_shots(selected_shots) if selected_shots else None
    selected_shots_sufficient = None
    if selected_shots and rec["shots"]:
        selected_shots_sufficient = selected_shots >= rec["shots"]

    return {
        "distribution": distribution,
        "requested_qubits": qubits,
        "evaluated_qubits": q_evaluated,
        "qubit_adjusted": q_evaluated != qubits,
        "scenario": scenario,
        "methods": rec["methods"],
        "methods_full": methods_full,
        "unique_method": rec.get("unique_method"),
        "shots": rec["shots"],
        "shots_pretty": format_shots(rec["shots"]),
        "selected_shots": selected_shots,
        "selected_shots_pretty": selected_shots_pretty,
        "selected_shots_sufficient": selected_shots_sufficient,
        "power": rec["power"],
        "stability": rec["stability"],
        "feasible": not rec.get("dagger", False),
    }


def all_rows():
    """Return all recommendation rows for the browser page, sorted for display."""
    rows = []
    for (dist, q, scn), rec in RECOMMENDATIONS.items():
        rows.append({
            "distribution": dist,
            "qubits": q,
            "scenario": scn,
            "methods": rec["methods"],
            "methods_full": [METHOD_NAMES[m] for m in rec["methods"]],
            "unique_method": rec.get("unique_method"),
            "shots": rec["shots"],
            "shots_pretty": format_shots(rec["shots"]),
            "power": rec["power"],
            "stability": rec["stability"],
            "feasible": not rec.get("dagger", False),
        })
    rows.sort(key=lambda r: (r["distribution"], r["qubits"], SCENARIOS.index(r["scenario"])))
    return rows
