from flask import Flask, render_template, request, redirect, url_for
from database import get_connection
from models import create_table

app = Flask(__name__)

# Create table on startup
create_table()

@app.route("/")
def index():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users ORDER BY created_at DESC;")
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("index.html", users=users)


@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]

    # INTENTIONAL GDPR VIOLATION (logging full PII)
    print(f"[LOG] New user registered: Name={name}, Email={email}, Phone={phone}")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (name, email, phone) VALUES (%s, %s, %s)",
        (name, email, phone)
    )
    conn.commit()
    cursor.close()
    conn.close()

    return redirect(url_for("index"))


@app.route("/delete/<int:user_id>")
def delete_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

