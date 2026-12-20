from flask import Flask, render_template, request, redirect, url_for
from werkzeug.security import generate_password_hash
import sqlite3

app = Flask(__name__)

DATABASE = "gifts.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS gifts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            receiver_name TEXT NOT NULL,
            gift_password TEXT NOT NULL,
            start_date TEXT,
            main_message TEXT,
            final_message TEXT
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":

        customer_name = request.form.get("customer_name", "").strip()
        receiver_name = request.form.get("receiver_name", "").strip()
        gift_password = request.form.get("gift_password", "").strip()

        if not customer_name or not receiver_name or not gift_password:
            return "من فضلك املأ اسم العميل واسم المستلم وكلمة المرور."

        password_hash = generate_password_hash(gift_password)

        conn = get_db()

        conn.execute("""
            INSERT INTO gifts (
                customer_name,
                receiver_name,
                gift_password,
                start_date,
                main_message,
                final_message
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            customer_name,
            receiver_name,
            password_hash,
            request.form.get("start_date", ""),
            request.form.get("main_message", ""),
            request.form.get("final_message", "")
        ))

        conn.commit()
        conn.close()
        return redirect(url_for("admin"))

    return render_template("admin.html")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)