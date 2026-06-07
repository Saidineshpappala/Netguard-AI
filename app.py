import os
import webbrowser
import threading
from flask import Flask, render_template, session, redirect, url_for
from database import init_db
from routes.auth_routes import auth_bp
from routes.traffic_routes import traffic_bp
from routes.ids_routes import ids_bp

app = Flask(__name__)
app.secret_key = os.urandom(24)

app.register_blueprint(auth_bp)
app.register_blueprint(traffic_bp)
app.register_blueprint(ids_bp)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    from database import get_db
    conn = get_db()
    user_id = session["user_id"]
    total_traffic = conn.execute("SELECT COUNT(*) FROM traffic_predictions WHERE user_id = ?", (user_id,)).fetchone()[0]
    total_ids = conn.execute("SELECT COUNT(*) FROM ids_predictions WHERE user_id = ?", (user_id,)).fetchone()[0]
    total_attacks = conn.execute("SELECT SUM(total_attacks) FROM ids_predictions WHERE user_id = ?", (user_id,)).fetchone()[0] or 0
    recent_traffic = conn.execute("SELECT * FROM traffic_predictions WHERE user_id = ? ORDER BY timestamp DESC LIMIT 5", (user_id,)).fetchall()
    recent_ids = conn.execute("SELECT * FROM ids_predictions WHERE user_id = ? ORDER BY timestamp DESC LIMIT 5", (user_id,)).fetchall()
    conn.close()
    return render_template("dashboard.html",
        username=session.get("username"),
        total_traffic=total_traffic,
        total_ids=total_ids,
        total_attacks=total_attacks,
        recent_traffic=recent_traffic,
        recent_ids=recent_ids
    )

@app.route("/history")
def history():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    from database import get_db
    conn = get_db()
    user_id = session["user_id"]
    traffic_history = conn.execute("SELECT * FROM traffic_predictions WHERE user_id = ? ORDER BY timestamp DESC", (user_id,)).fetchall()
    ids_history = conn.execute("SELECT * FROM ids_predictions WHERE user_id = ? ORDER BY timestamp DESC", (user_id,)).fetchall()
    conn.close()
    return render_template("history.html",
        username=session.get("username"),
        traffic_history=traffic_history,
        ids_history=ids_history
    )

def open_browser():
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == "__main__":
    init_db()
    threading.Timer(1.5, open_browser).start()
    app.run(debug=True, use_reloader=False)