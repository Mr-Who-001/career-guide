"""Flask website about IT professions."""
import os
import secrets
from datetime import timedelta
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, redirect, render_template, session, url_for
from flask_wtf import FlaskForm
from sqlalchemy.exc import IntegrityError

from data import db_session
from data.users import User
from forms.user import LoginForm, RegisterForm

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / '.env')
app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.getenv('SECRET_KEY') or secrets.token_hex(32),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE='Lax',
    PERMANENT_SESSION_LIFETIME=timedelta(days=30),
)
db_session.global_init(os.getenv('DB_PATH') or str(ROOT / 'db' / 'user.db'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if session.get('email'):
        return render_template('account.html', title='Аккаунт', form=FlaskForm(), email=session['email'])
    form = LoginForm()
    if form.validate_on_submit():
        email = form.username.data.strip().lower()
        with db_session.create_session() as db:
            user = db.query(User).filter(User.email == email).first()
            if user and user.check_password(form.password.data):
                session.clear()
                session['email'] = user.email
                session.permanent = bool(form.remember_me.data)
                return redirect(url_for('main'))
        return render_template('login.html', title='Авторизация', form=form,
                               message='Неверная почта или пароль')
    return render_template('login.html', title='Авторизация', form=form)


@app.post('/logout')
def logout():
    if FlaskForm().validate_on_submit():
        session.clear()
        return redirect(url_for('main'))
    return redirect(url_for('login'))


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        if form.password.data != form.password_again.data:
            return render_template('register.html', title='Регистрация', form=form,
                                   message='Пароли не совпадают')
        user = User(name=form.name.data.strip(), email=form.email.data.strip().lower())
        user.set_password(form.password.data)
        with db_session.create_session() as db:
            db.add(user)
            try:
                db.commit()
            except IntegrityError:
                db.rollback()
                return render_template('register.html', title='Регистрация', form=form,
                                       message='Такой пользователь уже есть')
        return redirect(url_for('login'))
    return render_template('register.html', title='Регистрация', form=form)


@app.route('/')
def main():
    return render_template('index.html', param1=session.get("email", "Вход"))


@app.route('/Android-developer')
def Android():
    return render_template('Android-developer.html', param1=session.get("email", "Вход"))


@app.route('/DevOps-engineer')
def DevOps():
    return render_template('DevOps-engineer.html', param1=session.get("email", "Вход"))


@app.route('/Information_Security_Analyst')
def Information_Security_Analyst():
    return render_template('Information_Security_Analyst.html', param1=session.get("email", "Вход"))


@app.route('/IOS-developer')
def IOS():
    return render_template('IOS-developer.html', param1=session.get("email", "Вход"))


@app.route('/Product_manager')
def Product_manager():
    return render_template('Product_manager.html', param1=session.get("email", "Вход"))


@app.route('/Project_manager')
def Project_manager():
    return render_template('Project_manager.html', param1=session.get("email", "Вход"))


@app.route('/SEO-specialist')
def SEO():
    return render_template('SEO-specialist.html', param1=session.get("email", "Вход"))


@app.route('/Soft')
def Soft():
    return render_template('Soft.html', param1=session.get("email", "Вход"))


@app.route('/UI-designer')
def UI():
    return render_template('UI-designer.html', param1=session.get("email", "Вход"))


@app.route('/UX-designer')
def UX():
    return render_template('UX-designer.html', param1=session.get("email", "Вход"))


@app.route('/We')
def We():
    return render_template('We.html', param1=session.get("email", "Вход"))


@app.route('/Web-developer')
def Web():
    return render_template('Web-developer.html', param1=session.get("email", "Вход"))


if __name__ == '__main__':
    app.run(port=8080, host='127.0.0.1')
