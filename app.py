from flask import (
    Flask, render_template, redirect,
    url_for, flash
)

from flask_login import (
    LoginManager, login_user,
    login_required, logout_user,
    current_user
)
from flask_wtf.csrf import CSRFProtect
from config import Config
from database.models import db, bcrypt, User, EncryptedRecord
from security.encryption import encrypt_data, decrypt_data
from forms import RegistrationForm, LoginForm
from flask import request

app = Flask(__name__)
app.config.from_object(Config)
csrf = CSRFProtect(app)

db.init_app(app)
bcrypt.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
login_manager.login_message_category = "warning"


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return {
        "status": "success",
        "message": "Application is running"
    }


@app.route("/db-check")
def db_check():
    try:
        count = User.query.count()
        return {
            "status": "success",
            "database": "connected",
            "users": count
        }
    except Exception:
        app.logger.exception("Database check failed")
        return {"status": "error"}, 500


@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = RegistrationForm()

    if form.validate_on_submit():
        username = form.username.data.strip()
        email = form.email.data.strip().lower()

        existing_user = User.query.filter(
            (User.username == username) |
            (User.email == email)
        ).first()

        if existing_user:
            flash("Username or email already registered.", "danger")
            return render_template("register.html", form=form)

        user = User(
            username=username,
            email=email
        )

        user.set_password(form.password.data)

        db.session.add(user)
        db.session.commit()

        flash("Registration successful. Please log in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html", form=form)


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = LoginForm()

    if form.validate_on_submit():
        username = form.username.data.strip()

        user = User.query.filter_by(
            username=username
        ).first()

        if user and user.check_password(form.password.data):
            login_user(user)

            flash("Login successful!", "success")
            return redirect(url_for("dashboard"))

        flash("Invalid username or password.", "danger")

    return render_template("login.html", form=form)


@app.route("/dashboard")
@login_required
def dashboard():
    return render_template(
        "dashboard.html",
        user=current_user
    )


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "success")
    return redirect(url_for("login"))

@app.route("/secure-notes", methods=["GET", "POST"])
@login_required
def secure_notes():

    if request.method == "POST":

        content = request.form.get("content", "").strip()

        if not content:
            flash("Please enter some confidential information.", "danger")

        else:
            encrypted_content = encrypt_data(content)

            record = EncryptedRecord(
                user_id=current_user.id,
                encrypted_content=encrypted_content
            )

            db.session.add(record)
            db.session.commit()

            flash("Your confidential information was encrypted and saved!", "success")

            return redirect(url_for("secure_notes"))

    records = EncryptedRecord.query.filter_by(
        user_id=current_user.id
    ).order_by(EncryptedRecord.created_at.desc()).all()

    decrypted_records = []

    for record in records:
        decrypted_records.append({
            "id": record.id,
            "content": decrypt_data(record.encrypted_content),
            "created_at": record.created_at
        })

    return render_template(
        "secure_notes.html",
        records=decrypted_records
    )

if __name__ == "__main__":
    app.run(debug=True)