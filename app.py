"""Flask demonstration website for the paper.

    "How Many Shots Are Enough? An Empirical Study of Oracle
     Configuration Selection in Quantum Program Testing"

Allows reviewers to quickly look up the recommended statistical method and
minimum shot budget for a given (distribution pattern, qubit count, sampling
scenario) cell of Table III.
"""
from flask import Flask, jsonify, render_template, request

import data

app = Flask(__name__)


@app.route("/")
def index():
    return render_template(
        "index.html",
        n_records="7.9M",
        n_programs=23,
        n_mutants=631,
        n_methods=5,
        n_scenarios=3,
        n_shots=9,
    )


@app.route("/recommend")
def recommend():
    return render_template(
        "recommend.html",
        distributions=data.DISTRIBUTIONS,
        scenarios=data.SCENARIOS,
        qubits_by_dist=data.QUBITS,
        benchmarks=data.BENCHMARKS,
        method_names=data.METHOD_NAMES,
        shot_levels=data.SHOT_LEVELS,
    )


@app.route("/api/recommend", methods=["POST"])
def api_recommend():
    payload = request.get_json(force=True) or {}
    distribution = payload.get("distribution")
    scenario = payload.get("scenario")
    try:
        qubits = int(payload.get("qubits"))
    except (TypeError, ValueError):
        return jsonify({"error": "qubits must be an integer"}), 400
    try:
        selected_shots = int(payload.get("shots")) if payload.get("shots") is not None else None
    except (TypeError, ValueError):
        return jsonify({"error": "shots must be an integer"}), 400

    if distribution not in data.DISTRIBUTIONS:
        return jsonify({"error": f"unknown distribution: {distribution}"}), 400
    if scenario not in data.SCENARIOS:
        return jsonify({"error": f"unknown scenario: {scenario}"}), 400
    if qubits not in data.QUBITS[distribution]:
        return jsonify({"error": "qubits must be one of the evaluated values"}), 400
    if selected_shots is not None and selected_shots not in data.SHOT_LEVELS:
        return jsonify({"error": "shots must be one of the evaluated budgets"}), 400

    rec = data.lookup(distribution, qubits, scenario, selected_shots)
    if rec is None:
        return jsonify({"error": "no recommendation available for this cell"}), 404
    return jsonify(rec)


@app.route("/table")
def table():
    return render_template(
        "table.html",
        rows=data.all_rows(),
        distributions=data.DISTRIBUTIONS,
        scenarios=data.SCENARIOS,
        method_names=data.METHOD_NAMES,
    )


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
