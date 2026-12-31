
from flask import Flask, request, jsonify, session, send_from_directory
from werkzeug.security import check_password_hash
from pathlib import Path
from functools import wraps
import psutil
import time

from database import initialize_database, get_connection


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent

PORTAL_DIR = PROJECT_DIR / "student_portal"
ADMIN_DIR = PROJECT_DIR / "admin_dashboard"


# ==========================================
# 2. FLASK CONFIGURATION
# ==========================================

app = Flask(__name__)

app.secret_key = "replace-with-a-random-secret-before-deployment"

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

# Network monitoring initialization
previous_network_stats = psutil.net_io_counters()
previous_network_time = time.monotonic()

initialize_database()


# ==========================================
# 3. SECURITY SETTINGS
# ==========================================

FAILED_ATTEMPT_LIMIT = 4
TIME_WINDOW_MINUTES = 5


# ==========================================
# 4. ADMIN ACCESS CHECK
# ==========================================

def admin_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        if session.get("role") != "admin":
            return jsonify({
                "message": "Admin access required."
            }), 403

        return function(*args, **kwargs)

    return wrapper


# ==========================================
# 5. STUDENT PORTAL ROUTES
# ==========================================

@app.route("/")
def home():
    return send_from_directory(PORTAL_DIR, "index.html")


@app.route("/login")
def login_page():

    if session.get("role") == "admin":
        return "", 302, {"Location": "/admin_dashboard"}

    if session.get("role") == "student":
        return "", 302, {"Location": "/dashboard"}

    return send_from_directory(PORTAL_DIR, "login.html")


@app.route("/dashboard")
def dashboard_page():

    if session.get("role") != "student":
        return "", 302, {"Location": "/login"}

    return send_from_directory(PORTAL_DIR, "dashboard.html")


# ==========================================
# 6. COMMON LOGIN API
# ==========================================

@app.route("/api/login", methods=["POST"])
def login_api():

    data = request.get_json(silent=True) or {}

    username = data.get("username", "").strip()
    password = data.get("password", "")

    if not username or not password:
        return jsonify({
            "message": "Enter your username and password."
        }), 400

    connection = get_connection()
    cursor = connection.cursor()

    # First check admin account
    cursor.execute(
        """
        SELECT id, password_hash
        FROM admins
        WHERE username = ?
        """,
        (username,)
    )

    admin = cursor.fetchone()

    # Then check student account
    cursor.execute(
        """
        SELECT id, password_hash
        FROM students
        WHERE username = ?
        """,
        (username,)
    )

    student = cursor.fetchone()

    # Verify account and password
    account_role = None
    account = None

    if admin and check_password_hash(admin["password_hash"], password):
        account_role = "admin"
        account = admin

    elif student and check_password_hash(student["password_hash"], password):
        account_role = "student"
        account = student

    login_success = account is not None

    status = "SUCCESS" if login_success else "FAILED"

    # Record authentication event
    cursor.execute(
        """
        INSERT INTO auth_events
        (username, status, source_ip, user_agent)
        VALUES (?, ?, ?, ?)
        """,
        (
            username,
            status,
            request.remote_addr,
            request.headers.get("User-Agent", "")
        )
    )

    # ======================================
    # 7. FAILED LOGIN DETECTION
    # ======================================

    if not login_success:

        cursor.execute(
            """
            SELECT COUNT(*) AS failure_count
            FROM auth_events
            WHERE username = ?
            AND source_ip = ?
            AND status = 'FAILED'
            AND created_at >= datetime('now', ?)
            """,
            (
                username,
                request.remote_addr,
                f"-{TIME_WINDOW_MINUTES} minutes"
            )
        )

        failure_count = cursor.fetchone()["failure_count"]

        if failure_count >= FAILED_ATTEMPT_LIMIT:

            cursor.execute(
                """
                SELECT COUNT(*) AS alert_count
                FROM security_alerts
                WHERE username = ?
                AND source_ip = ?
                AND created_at >= datetime('now', '-5 minutes')
                """,
                (username, request.remote_addr)
            )

            existing_alert = cursor.fetchone()["alert_count"]

            if existing_alert == 0:

                cursor.execute(
                    """
                    INSERT INTO security_alerts
                    (username, source_ip, alert_type, severity, description)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        username,
                        request.remote_addr,
                        "BRUTE_FORCE_ATTEMPT",
                        "HIGH",
                        f"{failure_count} failed login attempts within 5 minutes"
                    )
                )

                print("SECURITY ALERT SAVED!")

        connection.commit()
        connection.close()

        return jsonify({
            "message": "Invalid username or password."
        }), 401

    # ======================================
    # 8. SUCCESSFUL LOGIN
    # ======================================

    session.clear()

    session["role"] = account_role
    session["username"] = username

    if account_role == "admin":
        session["admin_id"] = account["id"]
        redirect_url = "/admin_dashboard"

    else:
        session["student_id"] = account["id"]
        session["student_name"] = username
        redirect_url = "/dashboard"

    connection.commit()
    connection.close()

    return jsonify({
        "message": "Login successful.",
        "role": account_role,
        "redirect_url": redirect_url
    })


# ==========================================
# 9. CURRENT STUDENT API
# ==========================================

@app.route("/api/me")
def current_student():

    if session.get("role") != "student":
        return jsonify({
            "logged_in": False
        }), 401

    return jsonify({
        "logged_in": True,
        "student_name": session["student_name"]
    })


# ==========================================
# 10. LOGOUT API
# ==========================================

@app.route("/api/logout", methods=["POST"])
def logout():

    session.clear()

    return jsonify({
        "message": "Logged out successfully."
    })


# ==========================================
# 11. ADMIN DASHBOARD ROUTES
# ==========================================

@app.route("/admin_dashboard/")
@app.route("/admin_dashboard")
def admin_home():

    if session.get("role") != "admin":
        return "", 302, {"Location": "/login"}

    return send_from_directory(ADMIN_DIR, "index.html")


@app.route("/admin_dashboard/<path:filename>")
@admin_required
def admin_dashboard_files(filename):

    return send_from_directory(ADMIN_DIR, filename)


# ==========================================
# 12. ADMIN LOGIN ACTIVITY API
# ==========================================

@app.route("/api/admin/activity")
@admin_required
def admin_activity():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT username, status, source_ip, created_at
        FROM auth_events
        ORDER BY id DESC
        LIMIT 100
        """
    )

    events = [dict(row) for row in cursor.fetchall()]

    cursor.execute(
        """
        SELECT
            COUNT(*) AS total,
            SUM(CASE WHEN status = 'SUCCESS' THEN 1 ELSE 0 END) AS successful,
            SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END) AS failed
        FROM auth_events
        """
    )

    summary = dict(cursor.fetchone())

    summary["successful"] = summary["successful"] or 0
    summary["failed"] = summary["failed"] or 0

    connection.close()

    return jsonify({
        "events": events,
        "summary": summary
    })


# ==========================================
# 13. ADMIN SECURITY ALERTS API
# ==========================================

@app.route("/api/admin/alerts")
@admin_required
def admin_alerts():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM security_alerts
        ORDER BY id DESC
        LIMIT 100
        """
    )

    alerts = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return jsonify({
        "alerts": alerts,
        "total_alerts": len(alerts)
    })


# ==========================================
# 14. STUDENT PORTAL STATIC FILES
# ==========================================

@app.route("/student_portal/<path:filename>")
def student_portal_files(filename):

    return send_from_directory(PORTAL_DIR, filename)


# ==========================================
# 15. NETWORK TRAFFIC MONITORING
# ==========================================

@app.route("/api/admin/network-stats")
@admin_required
def network_stats():

    global previous_network_stats
    global previous_network_time

    current_stats = psutil.net_io_counters()
    current_time = time.monotonic()

    elapsed = current_time - previous_network_time

    if elapsed <= 0:
        elapsed = 1

    incoming_speed = (
        current_stats.bytes_recv -
        previous_network_stats.bytes_recv
    ) / elapsed / 1024

    outgoing_speed = (
        current_stats.bytes_sent -
        previous_network_stats.bytes_sent
    ) / elapsed / 1024

    previous_network_stats = current_stats
    previous_network_time = current_time

    return jsonify({
        "incoming_kbps": round(max(0, incoming_speed), 2),
        "outgoing_kbps": round(max(0, outgoing_speed), 2),
        "status": "connected"
    })


# ==========================================
# 16. RUN FLASK APPLICATION
# ==========================================

if __name__ == "__main__":

    print("\n================================")
    print("          UNISHIELD AI")
    print("================================")
    print("Student Portal: http://127.0.0.1:5000")
    print("Common Login: http://127.0.0.1:5000/login")
    print("Admin Dashboard: http://127.0.0.1:5000/admin_dashboard/")
    print("================================\n")

    app.run(debug=True)
