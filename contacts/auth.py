from . import db 
from .models import User
from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash


auth: object = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login() -> None:
    if request.method == 'POST':
        email: str  = request.form.get('email')
        password: str = request.form.get('password')

        user: object = User.query.filter_by(email=email).first()
        if user:
            if check_password_hash(user.password, password):
                flash('Logged in successfully!', category='success')
                login_user(user, remember=True)
                return redirect(url_for('views.root'))
            else:
                flash('E-mail of wachtwoord correct.', category='error')
        else:
            flash('E-mail of wachtwoord correct.', category='error')

    return render_template("login.html", user=current_user)


@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))


@auth.route('/sign-up', methods=['GET', 'POST'])
def signup() -> None:
    if request.method == 'POST':
        email: str = request.form.get('email')
        first_name: str = request.form.get('firstName')
        password1: str = request.form.get('password1')
        password2: str = request.form.get('password2')

        user: object = User.query.filter_by(email=email).first()
        if user:
            flash('Gebruiker bestaat al.', category='error')
        elif len(email) < 2:
            flash('E-mailadres is niet geldig.', category='error')
        elif len(first_name) < 3:
            flash('Voornaam is te klein.', category='error')
        elif password1 != password2:
            flash('Wachtwoorden komen niet overeen.', category='error')
        elif len(password1) < 8:
            flash('Wachtwoord is te klein.', category='error')
        else:
            new_user: object = User(email=email, first_name=first_name, password=generate_password_hash(password1))
            db.session.add(new_user)
            db.session.commit()
            login_user(new_user, remember=True)
            flash('Account created!', category='success')
            return redirect(url_for('views.root'))

    return render_template("sign_up.html", user=current_user)