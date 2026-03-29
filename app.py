from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "change-this-secret-key"  # À changer avant de déployer

# ─── ROUTES ────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name    = request.form.get("name", "").strip()
        email   = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        # ── Validation simple ──────────────────────────────────────────────
        if not name or not email or not message:
            flash("Merci de remplir tous les champs.", "error")
        else:
            # ── TODO : brancher un vrai service d'envoi d'e-mail ──────────
            # Exemple avec smtplib ou une API (Mailgun, Resend, EmailJS…)
            # Pour l'instant on simule l'envoi avec succès.
            flash(f"Merci {name} ! Votre message a bien été envoyé.", "success")
            return redirect(url_for("contact"))

    return render_template("contact.html")


# ─── LANCEMENT ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True)
