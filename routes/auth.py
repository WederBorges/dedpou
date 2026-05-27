from flask import Blueprint, current_app
from flask import render_template, request, flash, redirect, url_for
from sqlalchemy.orm import Session
from sqlalchemy import select
from models.user import User
import bcrypt
from flask_login import login_user, logout_user

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        input_email = request.form.get('email')
        input_senha = request.form.get('password').encode('utf-8')

        with Session(current_app.engine) as session:
            db_user = session.scalar(select(User).where(User.email == input_email))

            if not db_user:
                flash('Usuário não encontrado')
                return redirect(url_for('auth.login'))

            if bcrypt.checkpw(input_senha, db_user.password.encode('utf-8')):
                flash('Login realizado com sucesso')
                login_user(db_user)
                return redirect(url_for('main.hello'))
            else:
                flash('senha incorreta')
                return redirect(url_for('auth.login'))

    return render_template('login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':
        input_name = request.form.get('name')
        input_email = request.form.get('email')
        input_password_hashed = bcrypt.hashpw(
            request.form.get('password').encode('utf-8'), bcrypt.gensalt()
        )
        print(input_name, input_email, input_password_hashed)

        with Session(current_app.engine) as session:
            us_db = User(
                name=input_name,
                email=input_email,
                password=input_password_hashed.decode('utf-8'),
            )

            session.add(us_db)
            session.commit()
            session.refresh(us_db)

        flash('Usuário criado com sucesso')

    return render_template('register.html')


@auth_bp.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('main.hello'))
