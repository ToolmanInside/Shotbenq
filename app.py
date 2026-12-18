"""Flask demonstration website for the paper:

    "Empirical Search for Shot Budget Selection in Quantum Software Testing"

Allows interactive lookup of empirically selected shot budgets and statistical
methods (RQ1), comparison with theoretical estimation and early stopping (RQ2),
and inspection of improved baseline results under direct sampling (RQ3).
"""
from flask import Flask, jsonify, render_template, request

import data

app = Flask(__name__)


@app.route("/")
def index():
    return render_template(
        "index.html",
        paper_title=data.PAPER_TITLE,
        n_programs=25,
        n_mutants=750,
        n_repetitions=512,
        n_scenarios=len(data.SCENARIOS),
        n_methods=len(data.METHODS),
        n_base_budgets=len(data.BASE_BUDGETS),
        n_configs=75,
    )


@app.route("/recommend")
def recommend():
    return render_template(
        "recommend.html",
        paper_title=data.PAPER_TITLE,
        programs=data.PROGRAMS,
        qubits_by_program=data.QUBITS_BY_PROGRAM,
        scenarios=data.SCENARIOS,
        methods=data.METHODS,
        method_labels=data.METHOD_LABELS,
        method_full_names=data.METHOD_FULL_NAMES,
        base_budgets=data.BASE_BUDGETS,
    )


@app.route("/api/recommend", methods=["POST"])
def api_recommend():
    payload = request.get_json(force=True) or {}
    program = payload.get("program")
    scenario = payload.get("scenario")

    try:
        qubits = int(payload.get("qubits"))
    except (TypeError, ValueError):
        return jsonify({"error": "qubits must be an integer"}), 400

    raw_shots = payload.get("shots")
    custom_shots = None
    if raw_shots is not None and str(raw_shots).strip() != "":
        try:
            custom_shots = int(raw_shots)
        except (TypeError, ValueError):
            return jsonify({"error": "shots must be a positive integer"}), 400
        if custom_shots <= 0:
            return jsonify({"error": "shots must be a positive integer"}), 400

    if program not in data.QUBITS_BY_PROGRAM:
        return jsonify({"error": f"unknown program: {program}"}), 400
    if scenario not in data.SCENARIOS:
        return jsonify({"error": f"unknown scenario: {scenario}"}), 400
    if qubits not in data.QUBITS_BY_PROGRAM[program]:
        valid_q = ", ".join(str(q) for q in data.QUBITS_BY_PROGRAM[program])
        return jsonify({"error": f"invalid qubits for {program}; evaluated values: {valid_q}"}), 400

    rec = data.lookup(program, qubits, scenario, custom_shots)
    if rec is None:
        return jsonify({"error": "no recommendation available for this configuration"}), 404
    return jsonify(rec)


@app.route("/table")
def table():
    return render_template(
        "table.html",
        paper_title=data.PAPER_TITLE,
        rq1_rows=data.rq1_rows(),
        rq2_rows=data.rq2_rows(),
        rq3_summary=data.RQ3_SUMMARY,
        rq3_rows=data.rq3_rows(),
        programs=data.PROGRAMS,
        scenarios=data.SCENARIOS,
        methods=data.METHODS,
        method_labels=data.METHOD_LABELS,
        method_full_names=data.METHOD_FULL_NAMES,
    )


@app.route("/about")
def about():
    return render_template(
        "about.html",
        paper_title=data.PAPER_TITLE,
        programs=data.PROGRAMS,
        mutation_operators=data.MUTATION_OPERATORS,
        base_budgets=data.BASE_BUDGETS,
        method_full_names=data.METHOD_FULL_NAMES,
        method_labels=data.METHOD_LABELS,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
