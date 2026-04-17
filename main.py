# main.py
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "clave_secreta_segura"  # Necesaria para usar mensajes flash

# Simulación de base de datos en memoria
usuarios = {}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        # Validación simple
        if email in usuarios and usuarios[email]["password"] == password:
            flash("Inicio de sesión exitoso ✅", "success")
            return redirect(url_for("home"))
        else:
            flash("Correo o contraseña incorrectos ❌", "error")
            return redirect(url_for("login"))

    return render_template("login.html")

@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        # Validaciones básicas
        if not nombre or not email or not password or not confirm_password:
            flash("Por favor completa todos los campos.", "error")
            return redirect(url_for("registro"))

        if password != confirm_password:
            flash("Las contraseñas no coinciden.", "error")
            return redirect(url_for("registro"))

        if email in usuarios:
            flash("Este correo ya está registrado.", "error")
            return redirect(url_for("registro"))

        # Guardar usuario en la "base de datos"
        usuarios[email] = {"nombre": nombre, "password": password}
        flash("Registro exitoso 🎉 Ahora puedes iniciar sesión.", "success")
        return redirect(url_for("login"))

    return render_template("registro.html")

if __name__ == "__main__":
    app.run(debug=True)
