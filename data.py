"""Empirical study data extracted from the paper:

    "Empirical Search for Shot Budget Selection in Quantum Software Testing"

Includes:
- RQ1 (Tables 2, 3, 4): Empirical shot budgets and TPR (%) across 25 benchmark
  programs, 3 sampling scenarios, and 5 statistical methods (FPR <= 10%).
- RQ2 (Tables 5, 6, 7): Comparison of Empirical Shot Budget Selection,
  Theoretical Estimation, and Early Stopping on the independent test set.
- RQ3 (Tables 8, 9): Summary comparison of approaches and improved baseline
  results under Direct Sampling.
"""

PAPER_TITLE = "Empirical Search for Shot Budget Selection in Quantum Software Testing"

# Benchmark programs (25 total: 6 algorithm families + Random)
PROGRAMS = [
    {"id": "Bell", "name": "Bell", "full_name": "Bell State", "qubits": [2]},
    {"id": "BV", "name": "BV", "full_name": "Bernstein-Vazirani", "qubits": [4, 6, 8, 10]},
    {"id": "GHZ", "name": "GHZ", "full_name": "GHZ State", "qubits": [4, 6, 8, 10]},
    {"id": "Grover", "name": "Grover", "full_name": "Grover's Search", "qubits": [4, 6, 8, 10]},
    {"id": "QFT", "name": "QFT", "full_name": "Quantum Fourier Transform", "qubits": [4, 6, 8, 10]},
    {"id": "VQE", "name": "VQE", "full_name": "Variational Quantum Eigensolver", "qubits": [4, 6, 8, 10]},
    {"id": "Random", "name": "Random", "full_name": "Random Circuits (Qiskit)", "qubits": [4, 6, 8, 10]},
]

PROGRAM_IDS = [p["id"] for p in PROGRAMS]
QUBITS_BY_PROGRAM = {p["id"]: p["qubits"] for p in PROGRAMS}
PROGRAM_FULL_NAMES = {p["id"]: p["full_name"] for p in PROGRAMS}

SCENARIOS = ["Direct Sampling", "Inverse Test", "Swap Test"]

# Statistical methods (order matches Tables 2-4)
METHODS = ["Chi2", "G", "JSD", "KS", "Binomial"]
METHOD_LABELS = {
    "Chi2": "Chi-square",
    "G": "G-test",
    "JSD": "JSD",
    "KS": "K-S",
    "Binomial": "Binomial",
}
METHOD_FULL_NAMES = {
    "Chi2": "Pearson's Chi-squared Test",
    "G": "G-test (Log-Likelihood Ratio)",
    "JSD": "Jensen-Shannon Divergence",
    "KS": "Kolmogorov-Smirnov Test",
    "Binomial": "Binomial Test",
}

# Base empirical search budget grid B (Algorithm 1, Step 1)
BASE_BUDGETS = [
    100, 200, 400, 800, 1_600, 3_200, 6_400, 12_800, 25_600,
    51_200, 102_400, 204_800, 409_600, 819_200, 1_000_000,
]

# Best statistical method adopted by Empirical Search in RQ2/RQ3 per scenario
RQ2_EMPIRICAL_METHOD = {
    "Direct Sampling": "G-test",
    "Inverse Test": "Binomial",
    "Swap Test": "Binomial",
}

# =============================================================================
# RQ1: Tables 2, 3, 4 — Empirical shot budgets and TPR (%) on 18 dev mutants
# Structure: RQ1_DATA[scenario][(program, qubits)] = {method: (shots, tpr)}
# =============================================================================
RQ1_DATA = {
    # Table 2: Direct Sampling
    "Direct Sampling": {
        ("Bell", 2):     {"Chi2": (600, 68.50),       "G": (600, 68.50),       "JSD": (38_400, 68.44),    "KS": (9_600, 66.88),     "Binomial": (38_400, 52.13)},
        ("BV", 4):       {"Chi2": (150, 100.00),      "G": (150, 100.00),      "JSD": (150, 100.00),      "KS": (849, 100.00),      "Binomial": (150, 100.00)},
        ("BV", 6):       {"Chi2": (150, 100.00),      "G": (150, 100.00),      "JSD": (150, 100.00),      "KS": (150, 100.00),      "Binomial": (150, 100.00)},
        ("BV", 8):       {"Chi2": (212, 100.00),      "G": (212, 100.00),      "JSD": (212, 100.00),      "KS": (849, 100.00),      "Binomial": (150, 100.00)},
        ("BV", 10):      {"Chi2": (150, 100.00),      "G": (150, 100.00),      "JSD": (150, 100.00),      "KS": (600, 100.00),      "Binomial": (150, 100.00)},
        ("GHZ", 4):      {"Chi2": (300, 73.54),       "G": (300, 73.62),       "JSD": (9_600, 73.58),     "KS": (600, 72.43),       "Binomial": (614_400, 42.00)},
        ("GHZ", 6):      {"Chi2": (600, 73.49),       "G": (600, 73.49),       "JSD": (13_576, 73.62),    "KS": (27_152, 72.40),    "Binomial": (108_612, 36.52)},
        ("GHZ", 8):      {"Chi2": (307_200, 68.44),   "G": (307_200, 68.44),   "JSD": (153_600, 68.25),   "KS": (1_200, 66.85),     "Binomial": (19_200, 36.48)},
        ("GHZ", 10):     {"Chi2": (153_600, 78.98),   "G": (153_600, 78.98),   "JSD": (153_600, 78.99),   "KS": (38_400, 77.89),    "Binomial": (4_800, 20.64)},
        ("Grover", 4):   {"Chi2": (1_697, 100.00),    "G": (2_400, 100.00),    "JSD": (2_400, 100.00),    "KS": (9_600, 100.00),    "Binomial": (1_697, 100.00)},
        ("Grover", 6):   {"Chi2": (600, 97.25),       "G": (600, 97.24),       "JSD": (600, 97.24),       "KS": (600, 84.26),       "Binomial": (600, 99.65)},
        ("Grover", 8):   {"Chi2": (150, 100.00),      "G": (150, 100.00),      "JSD": (150, 100.00),      "KS": (600, 100.00),      "Binomial": (150, 100.00)},
        ("Grover", 10):  {"Chi2": (848, 99.91),       "G": (848, 99.90),       "JSD": (848, 99.90),       "KS": (4_800, 97.04),     "Binomial": (600, 100.00)},
        ("QFT", 4):      {"Chi2": (9_600, 78.74),     "G": (9_600, 78.81),     "JSD": (13_577, 78.75),    "KS": (153_600, 78.09),   "Binomial": (307_200, 68.48)},
        ("QFT", 6):      {"Chi2": (153_600, 89.41),   "G": (153_600, 89.45),   "JSD": (153_600, 89.42),   "KS": (1_000_000, 74.31), "Binomial": (76_800, 42.21)},
        ("QFT", 8):      {"Chi2": (1_000_000, 94.76), "G": (1_000_000, 94.79), "JSD": (307_200, 94.68),   "KS": (1_000_000, 84.19), "Binomial": (1_000_000, 49.09)},
        ("QFT", 10):     {"Chi2": (1_000_000, 89.57), "G": (1_000_000, 89.55), "JSD": (1_000_000, 89.55), "KS": (1_000_000, 79.71), "Binomial": (153_600, 31.07)},
        ("VQE", 4):      {"Chi2": (4_800, 100.00),    "G": (4_800, 100.00),    "JSD": (4_800, 100.00),    "KS": (38_400, 100.00),   "Binomial": (38_400, 95.23)},
        ("VQE", 6):      {"Chi2": (3_395, 89.50),     "G": (3_395, 89.54),     "JSD": (3_395, 89.54),     "KS": (76_800, 89.13),    "Binomial": (76_800, 89.33)},
        ("VQE", 8):      {"Chi2": (153_600, 78.79),   "G": (434_448, 78.92),   "JSD": (434_448, 78.92),   "KS": (614_400, 78.56),   "Binomial": (868_892, 47.30)},
        ("VQE", 10):     {"Chi2": (4_800, 89.37),     "G": (307_200, 89.33),   "JSD": (307_200, 89.33),   "KS": (108_612, 89.21),   "Binomial": (614_400, 73.48)},
        ("Random", 4):   {"Chi2": (307_200, 79.05),   "G": (307_200, 79.05),   "JSD": (307_200, 79.06),   "KS": (54_306, 78.04),    "Binomial": (76_800, 79.10)},
        ("Random", 6):   {"Chi2": (38_400, 94.73),    "G": (76_800, 94.77),    "JSD": (76_800, 94.77),    "KS": (614_400, 94.57),   "Binomial": (1_000_000, 62.99)},
        ("Random", 8):   {"Chi2": (19_200, 100.00),   "G": (19_200, 100.00),   "JSD": (19_200, 100.00),   "KS": (153_600, 100.00),  "Binomial": (614_400, 89.47)},
        ("Random", 10):  {"Chi2": (1_200, 100.00),    "G": (1_200, 100.00),    "JSD": (1_200, 100.00),    "KS": (108_612, 100.00),  "Binomial": (614_400, 87.19)},
    },
    # Table 3: Inverse Test
    "Inverse Test": {
        ("Bell", 2):     {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (600, 100.00),     "Binomial": (150, 100.00)},
        ("BV", 4):       {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (600, 100.00),     "Binomial": (150, 100.00)},
        ("BV", 6):       {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (150, 100.00),     "Binomial": (150, 100.00)},
        ("BV", 8):       {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (849, 100.00),     "Binomial": (150, 100.00)},
        ("BV", 10):      {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (600, 100.00),     "Binomial": (150, 100.00)},
        ("GHZ", 4):      {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (600, 100.00),     "Binomial": (150, 100.00)},
        ("GHZ", 6):      {"Chi2": (212, 100.00),    "G": (212, 100.00),    "JSD": (212, 100.00),    "KS": (849, 100.00),     "Binomial": (150, 100.00)},
        ("GHZ", 8):      {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (849, 100.00),     "Binomial": (150, 100.00)},
        ("GHZ", 10):     {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (150, 100.00),     "Binomial": (150, 100.00)},
        ("Grover", 4):   {"Chi2": (849, 100.00),    "G": (849, 100.00),    "JSD": (849, 100.00),    "KS": (9_600, 100.00),   "Binomial": (300, 100.00)},
        ("Grover", 6):   {"Chi2": (600, 97.75),     "G": (600, 97.75),     "JSD": (600, 97.75),     "KS": (848, 86.12),      "Binomial": (600, 99.98)},
        ("Grover", 8):   {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (600, 100.00),     "Binomial": (150, 100.00)},
        ("Grover", 10):  {"Chi2": (848, 100.00),    "G": (848, 100.00),    "JSD": (848, 100.00),    "KS": (4_800, 95.04),    "Binomial": (300, 100.00)},
        ("QFT", 4):      {"Chi2": (2_400, 100.00),  "G": (2_400, 100.00),  "JSD": (2_400, 100.00),  "KS": (9_600, 94.44),    "Binomial": (600, 99.96)},
        ("QFT", 6):      {"Chi2": (38_400, 100.00), "G": (38_400, 100.00), "JSD": (38_400, 100.00), "KS": (76_800, 94.44),   "Binomial": (13_577, 100.00)},
        ("QFT", 8):      {"Chi2": (27_153, 100.00), "G": (27_153, 100.00), "JSD": (27_153, 100.00), "KS": (108_612, 70.14),  "Binomial": (9_600, 100.00)},
        ("QFT", 10):     {"Chi2": (13_577, 100.00), "G": (13_577, 100.00), "JSD": (13_577, 100.00), "KS": (307_200, 94.44),  "Binomial": (6_788, 100.00)},
        ("VQE", 4):      {"Chi2": (3_395, 100.00),  "G": (3_395, 100.00),  "JSD": (3_395, 100.00),  "KS": (300, 94.44),      "Binomial": (849, 99.98)},
        ("VQE", 6):      {"Chi2": (1_200, 100.00),  "G": (1_200, 100.00),  "JSD": (1_200, 100.00),  "KS": (13_576, 100.00),  "Binomial": (300, 100.00)},
        ("VQE", 8):      {"Chi2": (1_200, 100.00),  "G": (1_200, 100.00),  "JSD": (1_200, 100.00),  "KS": (13_577, 100.00),  "Binomial": (425, 100.00)},
        ("VQE", 10):     {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (150, 100.00),     "Binomial": (150, 100.00)},
        ("Random", 4):   {"Chi2": (300, 100.00),    "G": (300, 100.00),    "JSD": (300, 100.00),    "KS": (1_697, 100.00),   "Binomial": (150, 100.00)},
        ("Random", 6):   {"Chi2": (3_395, 100.00),  "G": (3_395, 100.00),  "JSD": (3_395, 100.00),  "KS": (108_612, 100.00), "Binomial": (1_697, 100.00)},
        ("Random", 8):   {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (600, 100.00),     "Binomial": (150, 100.00)},
        ("Random", 10):  {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (150, 100.00),     "Binomial": (150, 100.00)},
    },
    # Table 4: Swap Test
    "Swap Test": {
        ("Bell", 2):     {"Chi2": (425, 100.00),    "G": (425, 100.00),    "JSD": (425, 100.00),    "KS": (2_400, 100.00),    "Binomial": (212, 100.00)},
        ("BV", 4):       {"Chi2": (300, 100.00),    "G": (300, 100.00),    "JSD": (300, 100.00),    "KS": (2_400, 100.00),    "Binomial": (150, 100.00)},
        ("BV", 6):       {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (300, 100.00),      "Binomial": (150, 100.00)},
        ("BV", 8):       {"Chi2": (425, 100.00),    "G": (425, 100.00),    "JSD": (425, 100.00),    "KS": (2_400, 100.00),    "Binomial": (212, 100.00)},
        ("BV", 10):      {"Chi2": (300, 100.00),    "G": (300, 100.00),    "JSD": (300, 100.00),    "KS": (600, 95.91),       "Binomial": (150, 100.00)},
        ("GHZ", 4):      {"Chi2": (300, 100.00),    "G": (300, 100.00),    "JSD": (300, 100.00),    "KS": (1_200, 99.95),     "Binomial": (150, 100.00)},
        ("GHZ", 6):      {"Chi2": (425, 100.00),    "G": (425, 100.00),    "JSD": (425, 100.00),    "KS": (2_400, 100.00),    "Binomial": (150, 100.00)},
        ("GHZ", 8):      {"Chi2": (300, 100.00),    "G": (300, 100.00),    "JSD": (300, 100.00),    "KS": (2_400, 100.00),    "Binomial": (150, 100.00)},
        ("GHZ", 10):     {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (300, 100.00),      "Binomial": (150, 100.00)},
        ("Grover", 4):   {"Chi2": (1_200, 100.00),  "G": (1_200, 100.00),  "JSD": (1_200, 100.00),  "KS": (27_153, 100.00),   "Binomial": (600, 100.00)},
        ("Grover", 6):   {"Chi2": (600, 95.01),     "G": (600, 95.01),     "JSD": (600, 95.01),     "KS": (2_400, 83.57),     "Binomial": (600, 99.77)},
        ("Grover", 8):   {"Chi2": (300, 100.00),    "G": (300, 100.00),    "JSD": (300, 100.00),    "KS": (1_697, 100.00),    "Binomial": (150, 100.00)},
        ("Grover", 10):  {"Chi2": (1_700, 100.00),  "G": (1_700, 100.00),  "JSD": (1_700, 100.00),  "KS": (6_790, 94.44),     "Binomial": (600, 100.00)},
        ("QFT", 4):      {"Chi2": (4_800, 100.00),  "G": (4_800, 100.00),  "JSD": (4_800, 100.00),  "KS": (27_154, 94.44),    "Binomial": (1_200, 99.99)},
        ("QFT", 6):      {"Chi2": (76_800, 100.00), "G": (76_800, 100.00), "JSD": (76_800, 100.00), "KS": (217_224, 94.44),   "Binomial": (27_153, 100.00)},
        ("QFT", 8):      {"Chi2": (54_306, 100.00), "G": (54_306, 100.00), "JSD": (54_306, 100.00), "KS": (434_448, 70.12),   "Binomial": (27_153, 100.00)},
        ("QFT", 10):     {"Chi2": (27_153, 100.00), "G": (27_153, 100.00), "JSD": (27_153, 100.00), "KS": (1_000_000, 94.44), "Binomial": (9_600, 100.00)},
        ("VQE", 4):      {"Chi2": (9_600, 100.00),  "G": (9_600, 100.00),  "JSD": (9_600, 100.00),  "KS": (1_200, 94.44),     "Binomial": (2_400, 100.00)},
        ("VQE", 6):      {"Chi2": (2_400, 100.00),  "G": (2_400, 100.00),  "JSD": (2_400, 100.00),  "KS": (54_306, 100.00),   "Binomial": (849, 100.00)},
        ("VQE", 8):      {"Chi2": (2_400, 100.00),  "G": (2_400, 100.00),  "JSD": (2_400, 100.00),  "KS": (54_306, 100.00),   "Binomial": (849, 99.99)},
        ("VQE", 10):     {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (425, 100.00),      "Binomial": (150, 100.00)},
        ("Random", 4):   {"Chi2": (600, 100.00),    "G": (600, 100.00),    "JSD": (600, 100.00),    "KS": (6_788, 100.00),    "Binomial": (425, 100.00)},
        ("Random", 6):   {"Chi2": (6_788, 100.00),  "G": (6_788, 100.00),  "JSD": (6_788, 100.00),  "KS": (76_800, 94.44),    "Binomial": (2_400, 100.00)},
        ("Random", 8):   {"Chi2": (425, 100.00),    "G": (425, 100.00),    "JSD": (425, 100.00),    "KS": (2_400, 100.00),    "Binomial": (150, 100.00)},
        ("Random", 10):  {"Chi2": (150, 100.00),    "G": (150, 100.00),    "JSD": (150, 100.00),    "KS": (300, 100.00),      "Binomial": (150, 100.00)},
    },
}

# =============================================================================
# RQ2: Tables 5, 6, 7 — Comparison on 12 independent test mutants (FPR <= 10%)
# Structure: RQ2_DATA[scenario][(program, qubits)] = {
#     "empirical": (shots, tpr),
#     "theoretical": (shots, tpr) or None,
#     "early_stopping": (shots, tpr) or None,
# }
# =============================================================================
RQ2_DATA = {
    # Table 5: Direct Sampling (Empirical uses G-test)
    "Direct Sampling": {
        ("Bell", 2):     {"empirical": (600, 60),       "theoretical": None, "early_stopping": None},
        ("BV", 4):       {"empirical": (150, 100),      "theoretical": None, "early_stopping": (2_000, 100)},
        ("BV", 6):       {"empirical": (150, 100),      "theoretical": None, "early_stopping": (2_000, 100)},
        ("BV", 8):       {"empirical": (212, 100),      "theoretical": None, "early_stopping": (2_000, 100)},
        ("BV", 10):      {"empirical": (150, 100),      "theoretical": None, "early_stopping": (2_000, 100)},
        ("GHZ", 4):      {"empirical": (300, 69),       "theoretical": None, "early_stopping": None},
        ("GHZ", 6):      {"empirical": (600, 76),       "theoretical": None, "early_stopping": None},
        ("GHZ", 8):      {"empirical": (307_200, 84),   "theoretical": None, "early_stopping": None},
        ("GHZ", 10):     {"empirical": (153_600, 84),   "theoretical": None, "early_stopping": None},
        ("Grover", 4):   {"empirical": (2_400, 97),     "theoretical": None, "early_stopping": (1_992.78, 99)},
        ("Grover", 6):   {"empirical": (600, 100),      "theoretical": None, "early_stopping": (2_000, 100)},
        ("Grover", 8):   {"empirical": (150, 72),       "theoretical": None, "early_stopping": (1_726.00, 83)},
        ("Grover", 10):  {"empirical": (848, 100),      "theoretical": None, "early_stopping": (2_000, 100)},
        ("QFT", 4):      {"empirical": (9_600, 76),     "theoretical": None, "early_stopping": None},
        ("QFT", 6):      {"empirical": (153_600, 92),   "theoretical": None, "early_stopping": None},
        ("QFT", 8):      {"empirical": (1_000_000, 84), "theoretical": None, "early_stopping": None},
        ("QFT", 10):     {"empirical": (1_000_000, 81), "theoretical": None, "early_stopping": None},
        ("VQE", 4):      {"empirical": (4_800, 100),    "theoretical": None, "early_stopping": None},
        ("VQE", 6):      {"empirical": (3_395, 84),     "theoretical": None, "early_stopping": None},
        ("VQE", 8):      {"empirical": (434_448, 84),   "theoretical": None, "early_stopping": None},
        ("VQE", 10):     {"empirical": (307_200, 92),   "theoretical": None, "early_stopping": None},
        ("Random", 4):   {"empirical": (307_200, 68),   "theoretical": None, "early_stopping": None},
        ("Random", 6):   {"empirical": (76_800, 84),    "theoretical": None, "early_stopping": None},
        ("Random", 8):   {"empirical": (19_200, 96),    "theoretical": None, "early_stopping": None},
        ("Random", 10):  {"empirical": (1_200, 100),    "theoretical": None, "early_stopping": None},
    },
    # Table 6: Inverse Test (Empirical uses Binomial)
    "Inverse Test": {
        ("Bell", 2):     {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("BV", 4):       {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("BV", 6):       {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("BV", 8):       {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("BV", 10):      {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("GHZ", 4):      {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("GHZ", 6):      {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("GHZ", 8):      {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("GHZ", 10):     {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("Grover", 4):   {"empirical": (300, 100),    "theoretical": (643, 100), "early_stopping": (1_954.87, 95)},
        ("Grover", 6):   {"empirical": (600, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("Grover", 8):   {"empirical": (150, 88),     "theoretical": (643, 93),  "early_stopping": (1_727.00, 83)},
        ("Grover", 10):  {"empirical": (300, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("QFT", 4):      {"empirical": (600, 96),     "theoretical": (643, 96),  "early_stopping": (1_609.74, 75)},
        ("QFT", 6):      {"empirical": (13_577, 100), "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("QFT", 8):      {"empirical": (9_600, 100),  "theoretical": (643, 100), "early_stopping": (1_987.51, 99)},
        ("QFT", 10):     {"empirical": (6_788, 100),  "theoretical": (643, 100), "early_stopping": (1_707.79, 77)},
        ("VQE", 4):      {"empirical": (849, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("VQE", 6):      {"empirical": (300, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("VQE", 8):      {"empirical": (425, 100),    "theoretical": (643, 100), "early_stopping": (1_997.71, 100)},
        ("VQE", 10):     {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("Random", 4):   {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("Random", 6):   {"empirical": (1_697, 91),   "theoretical": (643, 88),  "early_stopping": (1_711.12, 83)},
        ("Random", 8):   {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
        ("Random", 10):  {"empirical": (150, 100),    "theoretical": (643, 100), "early_stopping": (2_000, 100)},
    },
    # Table 7: Swap Test (Empirical uses Binomial)
    "Swap Test": {
        ("Bell", 2):     {"empirical": (212, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("BV", 4):       {"empirical": (150, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("BV", 6):       {"empirical": (150, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("BV", 8):       {"empirical": (212, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("BV", 10):      {"empirical": (150, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("GHZ", 4):      {"empirical": (150, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("GHZ", 6):      {"empirical": (150, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("GHZ", 8):      {"empirical": (150, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("GHZ", 10):     {"empirical": (150, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("Grover", 4):   {"empirical": (600, 100),    "theoretical": (1_287, 100), "early_stopping": (1_974.70, 97)},
        ("Grover", 6):   {"empirical": (600, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("Grover", 8):   {"empirical": (150, 85),     "theoretical": (1_287, 92),  "early_stopping": (1_765.20, 83)},
        ("Grover", 10):  {"empirical": (600, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("QFT", 4):      {"empirical": (1_200, 96),   "theoretical": (1_287, 96),  "early_stopping": (1_682.90, 76)},
        ("QFT", 6):      {"empirical": (27_153, 100), "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("QFT", 8):      {"empirical": (27_153, 100), "theoretical": (1_287, 100), "early_stopping": (1_990.41, 99)},
        ("QFT", 10):     {"empirical": (9_600, 100),  "theoretical": (1_287, 99),  "early_stopping": (1_790.77, 82)},
        ("VQE", 4):      {"empirical": (2_400, 100),  "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("VQE", 6):      {"empirical": (849, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("VQE", 8):      {"empirical": (849, 100),    "theoretical": (1_287, 100), "early_stopping": (1_998.10, 100)},
        ("VQE", 10):     {"empirical": (150, 99),     "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("Random", 4):   {"empirical": (425, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("Random", 6):   {"empirical": (2_400, 90),   "theoretical": (1_287, 88),  "early_stopping": (1_738.95, 83)},
        ("Random", 8):   {"empirical": (150, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
        ("Random", 10):  {"empirical": (150, 100),    "theoretical": (1_287, 100), "early_stopping": (2_000, 100)},
    },
}

# =============================================================================
# RQ3: Table 8 — Summary comparison of three shot budget selection approaches
# =============================================================================
RQ3_SUMMARY = [
    {
        "approach": "Empirical Search",
        "budget_selection": "Searches for budgets based on measured TPR and FPR",
        "requirements": "Program mutants and repeated testing executions",
        "valid_direct": "25/25",
        "valid_inverse": "25/25",
        "valid_swap": "25/25",
    },
    {
        "approach": "Theoretical Estimation",
        "budget_selection": "Calculates budgets using analytical formulas",
        "requirements": "Error tolerance settings, fidelity assumptions, and statistical test conditions",
        "valid_direct": "0/25 (24/25 improved)",
        "valid_inverse": "25/25",
        "valid_swap": "25/25",
    },
    {
        "approach": "Early Stopping (BSV)",
        "budget_selection": "Stops sampling when the Bayesian verification criterion is met, or the shot limit is reached",
        "requirements": "Target properties, prior information, and stopping criteria",
        "valid_direct": "8/25 (20/25 improved)",
        "valid_inverse": "25/25",
        "valid_swap": "25/25",
    },
]

# =============================================================================
# RQ3: Table 9 — Improved baselines under Direct Sampling (FPR <= 10%)
# Gray cells mark the best integer-rounded TPR, breaking ties by fewer shots.
# =============================================================================
RQ3_DIRECT_IMPROVED = {
    ("Bell", 2):     {"empirical": (600, 60.25),       "theoretical": (1_090, 60.58),  "early_stopping": (2_630.02, 30.63)},
    ("BV", 4):       {"empirical": (150, 100.00),      "theoretical": (1_880, 100.00), "early_stopping": (2_000, 100.00)},
    ("BV", 6):       {"empirical": (150, 100.00),      "theoretical": (3_325, 100.00), "early_stopping": (2_000, 100.00)},
    ("BV", 8):       {"empirical": (212, 100.00),      "theoretical": (6_156, 100.00), "early_stopping": (2_000, 100.00)},
    ("BV", 10):      {"empirical": (150, 100.00),      "theoretical": (11_788, 100.00),"early_stopping": (2_000, 100.00)},
    ("GHZ", 4):      {"empirical": (300, 68.54),       "theoretical": (1_880, 68.12),  "early_stopping": (2_758.23, 30.94)},
    ("GHZ", 6):      {"empirical": (600, 76.48),       "theoretical": (3_325, 76.11),  "early_stopping": (3_474.83, 47.59)},
    ("GHZ", 8):      {"empirical": (307_200, 84.00),   "theoretical": (6_156, 84.16),  "early_stopping": (3_741.64, 55.05)},
    ("GHZ", 10):     {"empirical": (153_600, 84.18),   "theoretical": (11_788, 83.95), "early_stopping": (2_943.66, 32.13)},
    ("Grover", 4):   {"empirical": (2_400, 96.74),     "theoretical": (1_880, 99.54),  "early_stopping": (1_993.71, 99.53)},
    ("Grover", 6):   {"empirical": (600, 99.89),       "theoretical": (3_325, 100.00), "early_stopping": (2_000, 100.00)},
    ("Grover", 8):   {"empirical": (150, 71.55),       "theoretical": None,            "early_stopping": (1_725.80, 83.33)},
    ("Grover", 10):  {"empirical": (848, 99.95),       "theoretical": (11_788, 100.00),"early_stopping": (2_000, 100.00)},
    ("QFT", 4):      {"empirical": (9_600, 76.06),     "theoretical": (1_880, 72.85),  "early_stopping": (3_179.65, 51.45)},
    ("QFT", 6):      {"empirical": (153_600, 92.15),   "theoretical": (3_325, 92.07),  "early_stopping": None},
    ("QFT", 8):      {"empirical": (1_000_000, 84.07), "theoretical": (6_156, 84.33),  "early_stopping": (4_020.74, 66.50)},
    ("QFT", 10):     {"empirical": (1_000_000, 80.97), "theoretical": (11_788, 75.68), "early_stopping": (3_800.25, 55.89)},
    ("VQE", 4):      {"empirical": (4_800, 100.00),    "theoretical": (1_880, 100.00), "early_stopping": (4_116.06, 74.84)},
    ("VQE", 6):      {"empirical": (3_395, 84.29),     "theoretical": (3_325, 84.18),  "early_stopping": (4_712.48, 84.29)},
    ("VQE", 8):      {"empirical": (434_448, 84.47),   "theoretical": (6_156, 84.23),  "early_stopping": (4_762.34, 84.64)},
    ("VQE", 10):     {"empirical": (307_200, 92.01),   "theoretical": (11_788, 91.67), "early_stopping": None},
    ("Random", 4):   {"empirical": (307_200, 68.12),   "theoretical": (1_880, 68.23),  "early_stopping": None},
    ("Random", 6):   {"empirical": (76_800, 84.29),    "theoretical": (3_325, 77.77),  "early_stopping": None},
    ("Random", 8):   {"empirical": (19_200, 95.61),    "theoretical": (6_156, 94.04),  "early_stopping": None},
    ("Random", 10):  {"empirical": (1_200, 99.76),     "theoretical": (11_788, 100.00),"early_stopping": (5_298.36, 99.97)},
}

# Table 1: Quantum gate mutation operators
MUTATION_OPERATORS = [
    {
        "type": "Gate Insertion",
        "operation": (
            "Insert a gate at any position in the circuit, including the beginning and end. "
            "Single-qubit gates are selected from {H, X, Y, Z, S, T, SX}, and two-qubit gates "
            "from {CX, CZ, SWAP}. Valid qubit assignments are enumerated, including both "
            "control qubit and target qubit."
        ),
    },
    {
        "type": "Gate Deletion",
        "operation": "Remove an existing gate from the circuit. Every gate is considered a deletion candidate.",
    },
    {
        "type": "Gate Replacement",
        "operation": (
            "Replace a gate with another valid operation. Non-parameterized single-qubit gates "
            "are replaced within the fixed gate set. Each parameterized gate in {RX, RY, RZ, P} "
            "is replaced with another gate from the same set while preserving its original angle. "
            "Two-qubit gates are replaced with {CX, CZ, SWAP}."
        ),
    },
    {
        "type": "Parameter Perturbation",
        "operation": (
            "Modify one parameter of a parameterized gate by an offset selected from "
            "{±0.05pi, ±0.1pi, ±0.25pi, ±0.5pi}."
        ),
    },
]


def format_shots(n):
    """Format shot counts with thousands separators (preserving decimals if float)."""
    if n is None:
        return "—"
    if isinstance(n, float) and not n.is_integer():
        return f"{n:,.2f}"
    return f"{int(round(n)):,}"


def _best_rq1_methods(cell):
    """Return list of method keys achieving max TPR, breaking ties by min shots."""
    best_tpr = max(v[1] for v in cell.values())
    top_methods = [m for m, v in cell.items() if v[1] == best_tpr]
    min_shots = min(cell[m][0] for m in top_methods)
    return [m for m in top_methods if cell[m][0] == min_shots]


def _best_approach_keys(entry, round_tpr=False):
    """Return list of approach keys achieving best TPR, breaking ties by min shots."""
    valid = {k: v for k, v in entry.items() if v is not None}
    if not valid:
        return []
    score = (lambda tpr: int(round(tpr))) if round_tpr else (lambda tpr: tpr)
    best_tpr = max(score(v[1]) for v in valid.values())
    top = [k for k, v in valid.items() if score(v[1]) == best_tpr]
    min_shots = min(valid[k][0] for k in top)
    return [k for k in top if valid[k][0] == min_shots]


def lookup(program, qubits, scenario, custom_shots=None):
    """Return RQ1 recommendation + all 5 methods + RQ2/RQ3 comparisons for a cell."""
    if program not in QUBITS_BY_PROGRAM or scenario not in SCENARIOS:
        return None
    key = (program, qubits)
    rq1_cell = RQ1_DATA[scenario].get(key)
    if rq1_cell is None:
        return None

    best_methods = _best_rq1_methods(rq1_cell)
    best_shots = rq1_cell[best_methods[0]][0]
    best_tpr = rq1_cell[best_methods[0]][1]

    # Detailed 5-method breakdown
    methods_detail = []
    for m in METHODS:
        shots, tpr = rq1_cell[m]
        methods_detail.append({
            "key": m,
            "label": METHOD_LABELS[m],
            "full_name": METHOD_FULL_NAMES[m],
            "shots": shots,
            "shots_pretty": format_shots(shots),
            "tpr": tpr,
            "is_best": m in best_methods,
        })

    # RQ2 comparison on independent test set
    rq2_raw = RQ2_DATA[scenario][key]
    rq2_best = _best_approach_keys(rq2_raw, round_tpr=False)
    rq2_comparison = {}
    for k in ("empirical", "theoretical", "early_stopping"):
        val = rq2_raw[k]
        rq2_comparison[k] = None if val is None else {
            "shots": val[0],
            "shots_pretty": format_shots(val[0]),
            "tpr": val[1],
            "is_best": k in rq2_best,
        }

    # RQ3 improved baselines (Direct Sampling only)
    rq3_improved = None
    if scenario == "Direct Sampling":
        rq3_raw = RQ3_DIRECT_IMPROVED[key]
        rq3_best = _best_approach_keys(rq3_raw, round_tpr=True)
        rq3_improved = {}
        for k in ("empirical", "theoretical", "early_stopping"):
            val = rq3_raw[k]
            rq3_improved[k] = None if val is None else {
                "shots": val[0],
                "shots_pretty": format_shots(val[0]),
                "tpr": val[1],
                "is_best": k in rq3_best,
            }

    custom_comparison = None
    if custom_shots is not None:
        custom_comparison = {
            "shots": custom_shots,
            "shots_pretty": format_shots(custom_shots),
            "sufficient_for_best": custom_shots >= best_shots,
            "ratio": round(custom_shots / best_shots, 2) if best_shots > 0 else None,
        }

    return {
        "program": program,
        "program_full_name": PROGRAM_FULL_NAMES[program],
        "qubits": qubits,
        "scenario": scenario,
        "best_methods": best_methods,
        "best_methods_labels": [METHOD_LABELS[m] for m in best_methods],
        "best_methods_full": [METHOD_FULL_NAMES[m] for m in best_methods],
        "best_shots": best_shots,
        "best_shots_pretty": format_shots(best_shots),
        "best_tpr": best_tpr,
        "methods_detail": methods_detail,
        "rq2_empirical_method": RQ2_EMPIRICAL_METHOD[scenario],
        "rq2": rq2_comparison,
        "rq3_improved": rq3_improved,
        "custom_comparison": custom_comparison,
    }


def rq1_rows():
    """All 75 rows for RQ1 (Tables 2, 3, 4)."""
    rows = []
    for scenario in SCENARIOS:
        for p in PROGRAMS:
            for q in p["qubits"]:
                cell = RQ1_DATA[scenario][(p["id"], q)]
                best = _best_rq1_methods(cell)
                rows.append({
                    "scenario": scenario,
                    "program": p["id"],
                    "qubits": q,
                    "best_methods": best,
                    "cells": {
                        m: {
                            "shots": cell[m][0],
                            "shots_pretty": format_shots(cell[m][0]),
                            "tpr": cell[m][1],
                            "is_best": m in best,
                        }
                        for m in METHODS
                    },
                })
    return rows


def rq2_rows():
    """All 75 rows for RQ2 (Tables 5, 6, 7)."""
    rows = []
    for scenario in SCENARIOS:
        for p in PROGRAMS:
            for q in p["qubits"]:
                entry = RQ2_DATA[scenario][(p["id"], q)]
                best = _best_approach_keys(entry, round_tpr=False)
                row = {
                    "scenario": scenario,
                    "program": p["id"],
                    "qubits": q,
                    "empirical_method": RQ2_EMPIRICAL_METHOD[scenario],
                }
                for k in ("empirical", "theoretical", "early_stopping"):
                    val = entry[k]
                    row[k] = None if val is None else {
                        "shots": val[0],
                        "shots_pretty": format_shots(val[0]),
                        "tpr": val[1],
                        "is_best": k in best,
                    }
                rows.append(row)
    return rows


def rq3_rows():
    """All 25 rows for RQ3 Improved Direct Sampling (Table 9)."""
    rows = []
    for p in PROGRAMS:
        for q in p["qubits"]:
            entry = RQ3_DIRECT_IMPROVED[(p["id"], q)]
            best = _best_approach_keys(entry, round_tpr=True)
            row = {"program": p["id"], "qubits": q}
            for k in ("empirical", "theoretical", "early_stopping"):
                val = entry[k]
                row[k] = None if val is None else {
                    "shots": val[0],
                    "shots_pretty": format_shots(val[0]),
                    "tpr": val[1],
                    "is_best": k in best,
                }
            rows.append(row)
    return rows
