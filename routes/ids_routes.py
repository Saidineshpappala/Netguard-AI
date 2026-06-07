from flask import Blueprint, request, session, jsonify, render_template, redirect, url_for, send_file
from database import get_db
from utils.ids_predictor import predict
import pandas as pd
import json
import io

ids_bp = Blueprint("ids", __name__)

def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return decorated

@ids_bp.route("/ids")
@login_required
def ids_dashboard():
    return render_template("ids_dashboard.html", username=session.get("username"))

@ids_bp.route("/ids/predict", methods=["POST"])
@login_required
def ids_predict():
    file = request.files.get("file")
    if not file:
        return jsonify({"error": "No file provided."}), 400

    try:
        df = pd.read_csv(file)
        results = predict(df)
        total_rows = len(results)
        total_attacks = sum(1 for r in results if r["is_attack"])

        label_counts = {}
        for r in results:
            label_counts[r["predicted"]] = label_counts.get(r["predicted"], 0) + 1

        conn = get_db()
        conn.execute(
            "INSERT INTO ids_predictions (user_id, filename, mode, total_rows, total_attacks, results) VALUES (?, ?, ?, ?, ?, ?)",
            (session["user_id"], file.filename, "upload", total_rows, total_attacks, json.dumps(results))
        )
        conn.commit()
        conn.close()

        return jsonify({
            "results": results,
            "total_rows": total_rows,
            "total_attacks": total_attacks,
            "label_counts": label_counts
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@ids_bp.route("/ids/simulate", methods=["POST"])
@login_required
def ids_simulate():
    file = request.files.get("file")
    if not file:
        return jsonify({"error": "No file provided."}), 400

    try:
        df = pd.read_csv(file)
        results = predict(df)
        total_rows = len(results)
        total_attacks = sum(1 for r in results if r["is_attack"])

        label_counts = {}
        for r in results:
            label_counts[r["predicted"]] = label_counts.get(r["predicted"], 0) + 1

        conn = get_db()
        conn.execute(
            "INSERT INTO ids_predictions (user_id, filename, mode, total_rows, total_attacks, results) VALUES (?, ?, ?, ?, ?, ?)",
            (session["user_id"], file.filename, "simulation", total_rows, total_attacks, json.dumps(results))
        )
        conn.commit()
        conn.close()

        return jsonify({
            "results": results,
            "total_rows": total_rows,
            "total_attacks": total_attacks,
            "label_counts": label_counts
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@ids_bp.route("/ids/download", methods=["POST"])
@login_required
def ids_download():
    data = request.get_json()
    results = data.get("results", [])
    df = pd.DataFrame(results)
    output = io.StringIO()
    df.to_csv(output, index=False)
    output.seek(0)
    return send_file(
        io.BytesIO(output.getvalue().encode()),
        mimetype="text/csv",
        as_attachment=True,
        download_name="ids_results.csv"
    )