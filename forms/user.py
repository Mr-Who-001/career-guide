from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, SubmitField, EmailField,  BooleanField
from wtforms.validators import DataRequired, Email, Length


class RegisterForm(FlaskForm):
    email = EmailField('Почта', validators=[DataRequired(), Email(), Length(max=254)])
    password = PasswordField('Пароль', validators=[DataRequired(), Length(min=8, max=128)])
    password_again = PasswordField('Повторите пароль', validators=[DataRequired()])
    name = StringField('Никнейм', validators=[DataRequired(), Length(max=80)])
    submit = SubmitField('Зарегистрироваться')


class LoginForm(FlaskForm):
    username = StringField('Почта', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    remember_me = BooleanField('Запомнить меня')
    submit = SubmitField('Войти')