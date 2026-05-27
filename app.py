from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "contactos_secret_key"

DB_PATH = "contacts.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            name    TEXT    NOT NULL,
            phone   TEXT    NOT NULL,
            email   TEXT,
            address TEXT
        )
    """)
    conn.commit()
    conn.close()


# ── LIST ──────────────────────────────────────────────
@app.route("/")
def index():
    query  = request.args.get("q", "").strip()
    conn   = get_db()
    if query:
        contacts = conn.execute(
            "SELECT * FROM contacts WHERE name LIKE ? OR phone LIKE ? ORDER BY name",
            (f"%{query}%", f"%{query}%")
        ).fetchall()
    else:
        contacts = conn.execute("SELECT * FROM contacts ORDER BY name").fetchall()
    conn.close()
    return render_template("index.html", contacts=contacts, query=query)


# ── CREATE ────────────────────────────────────────────
@app.route("/new", methods=["GET", "POST"])
def new_contact():
    if request.method == "POST":
        name    = request.form["name"].strip()
        phone   = request.form["phone"].strip()
        email   = request.form.get("email", "").strip()
        address = request.form.get("address", "").strip()

        if not name or not phone:
            flash("Nombre y teléfono son obligatorios.", "error")
            return render_template("form.html", action="Agregar", contact=None)

        conn = get_db()
        conn.execute(
            "INSERT INTO contacts (name, phone, email, address) VALUES (?, ?, ?, ?)",
            (name, phone, email, address)
        )
        conn.commit()
        conn.close()
        flash("Contacto agregado.", "success")
        return redirect(url_for("index"))

    return render_template("form.html", action="Agregar", contact=None)


# ── EDIT ──────────────────────────────────────────────
@app.route("/edit/<int:contact_id>", methods=["GET", "POST"])
def edit_contact(contact_id):
    conn    = get_db()
    contact = conn.execute("SELECT * FROM contacts WHERE id = ?", (contact_id,)).fetchone()
    if not contact:
        conn.close()
        flash("Contacto no encontrado.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        name    = request.form["name"].strip()
        phone   = request.form["phone"].strip()
        email   = request.form.get("email", "").strip()
        address = request.form.get("address", "").strip()

        if not name or not phone:
            flash("Nombre y teléfono son obligatorios.", "error")
            return render_template("form.html", action="Editar", contact=contact)

        conn.execute(
            "UPDATE contacts SET name=?, phone=?, email=?, address=? WHERE id=?",
            (name, phone, email, address, contact_id)
        )
        conn.commit()
        conn.close()
        flash("Contacto actualizado.", "success")
        return redirect(url_for("index"))

    conn.close()
    return render_template("form.html", action="Editar", contact=contact)


# ── DELETE ────────────────────────────────────────────
@app.route("/delete/<int:contact_id>", methods=["POST"])
def delete_contact(contact_id):
    conn = get_db()
    conn.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
    conn.commit()
    conn.close()
    flash("Contacto eliminado.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
