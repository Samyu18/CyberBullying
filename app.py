# from flask import Flask, render_template, request, redirect, url_for, send_file, g
from flask import Flask, render_template, request, redirect, url_for, send_file, flash,g

from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from model import detect_bullying
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

app = Flask(__name__)
app.secret_key = "cyber_ai_secret"

# ---------------- LOGIN MANAGER ----------------
login_manager = LoginManager(app)
login_manager.login_view = "login"

@login_manager.unauthorized_handler
def unauthorized():
    return redirect(url_for("login"))

@app.route("/favicon.ico")
def favicon():
    return "", 204

# ---------------- DATABASE ----------------
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect("database.db")
    return g.db

@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db:
        db.close()

# ---------------- CREATE TABLES ----------------
db = sqlite3.connect("database.db")
db.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

db.execute("""
CREATE TABLE IF NOT EXISTS threat (
    username TEXT PRIMARY KEY,
    low INTEGER DEFAULT 0,
    medium INTEGER DEFAULT 0,
    high INTEGER DEFAULT 0,
    status TEXT DEFAULT 'Normal'
)
""")
db.execute("""
CREATE TABLE IF NOT EXISTS bystander_actions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    offender TEXT,
    supporter TEXT,
    action TEXT
)
""")

db.commit()
db.close()

# ---------------- USER CLASS ----------------
class User(UserMixin):
    def __init__(self, id, username, role):
        self.id = id
        self.username = username
        self.role = role

@login_manager.user_loader
def load_user(uid):
    u = get_db().execute(
        "SELECT id, username, role FROM users WHERE id=?",
        (uid,)
    ).fetchone()
    return User(*u) if u else None

# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        logout_user()

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        db = get_db()

        existing = db.execute(
            "SELECT id FROM users WHERE username=?",
            (username,)
        ).fetchone()

        if existing:
            return render_template(
                "register.html",
                error="Username already exists. Please choose another."
            )

        db.execute(
            "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
            (username, generate_password_hash(password), "user")
        )
        db.commit()
        return redirect("/login")

    return render_template("register.html")

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET","POST"])
def login():
    if current_user.is_authenticated:
        logout_user()

    if request.method == "POST":
        u = get_db().execute(
            "SELECT * FROM users WHERE username=?",
            (request.form["username"],)
        ).fetchone()

        if u and check_password_hash(u[2], request.form["password"]):
            login_user(User(u[0], u[1], u[3]))
            return redirect("/")

    return render_template("login.html")

# ---------------- LOGOUT ----------------
@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect("/login")

# ---------------- DASHBOARD ----------------
@app.route("/", methods=["GET", "POST"])
@login_required
def dashboard():
    db = get_db()

    if request.method == "POST":
        msg = request.form["message"]
        label, sev, score = detect_bullying(msg)

        rec = db.execute(
            "SELECT * FROM threat WHERE username=?",
            (current_user.username,)
        ).fetchone()

        if not rec:
            db.execute("INSERT INTO threat(username) VALUES(?)", (current_user.username,))
            rec = (current_user.username, 0, 0, 0, "Normal")

        if sev == "Low":
            db.execute("UPDATE threat SET low=low+1 WHERE username=?", (current_user.username,))
        elif sev == "Medium":
            db.execute("UPDATE threat SET medium=medium+1 WHERE username=?", (current_user.username,))
        elif sev == "High":
            db.execute("UPDATE threat SET high=high+1 WHERE username=?", (current_user.username,))

        low, med, high = db.execute(
            "SELECT low, medium, high FROM threat WHERE username=?",
            (current_user.username,)
        ).fetchone()

        if high >= 3:
            status = "REPORTED"
        elif high == 2:
            status = "BLOCKED"
        elif high == 1:
            status = "WARNING"
        else:
            status = "NORMAL"

        db.execute(
            "UPDATE threat SET status=? WHERE username=?",
            (status, current_user.username)
        )
        db.commit()

        risk = min(low * 10 + med * 25 + high * 40, 100)

        return render_template(
            "result.html",
            message=msg,
            severity=sev,
            score=score,
            low=low,
            medium=med,
            high=high,
            risk=risk,
            status=status
        )

    return render_template("dashboard.html")

# ---------------- PDF LEGAL NOTICE ----------------
@app.route("/download_notice")
@login_required
def download_notice():
    file = "notice.pdf"
    c = canvas.Canvas(file, pagesize=A4)
    c.drawString(50, 800, "OFFICIAL CYBER SAFETY WARNING")
    c.drawString(50, 760, f"User: {current_user.username}")
    c.drawString(50, 720, "Violation of IT Act & IPC provisions detected.")
    c.drawString(50, 680, "Further misuse may lead to legal action.")
    c.save()
    return send_file(file, as_attachment=True)

# ---------------- ADMIN PANEL ----------------
@app.route("/admin")
@login_required
def admin():
    if current_user.role != "admin":
        return "Access Denied"

    data = get_db().execute("""
        SELECT 
            u.username,
            COALESCE(t.low, 0),
            COALESCE(t.medium, 0),
            COALESCE(t.high, 0),
            COALESCE(t.status, 'Normal')
        FROM users u
        LEFT JOIN threat t
        ON u.username = t.username
    """).fetchall()
    bystanders = get_db().execute(
        "SELECT offender, supporter, action FROM bystander_actions"
    ).fetchall()

    return render_template(
        "admin.html",
        data=data,
        bystanders=bystanders
    )


    return render_template("admin.html", data=data)

@app.route("/bystander_action", methods=["POST"])
@login_required
def bystander_action():
    offender = request.form["offender"]
    action = request.form["action"]

    db = get_db()
    db.execute(
        "INSERT INTO bystander_actions (offender, supporter, action) VALUES (?, ?, ?)",
        (offender, current_user.username, action)
    )
    db.commit()

    # return redirect("/")
    flash("Thank you for helping keep the community safe.", "success")
    return redirect("/")



# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
