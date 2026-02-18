"""
Auth routes: register, login, logout.
"""
from flask import Blueprint, request, redirect, url_for, flash, render_template

from backend.auth import (
    login_user_safe,
    register_user_safe,
    logout_user as do_logout,
)

auth = Blueprint('auth', __name__, url_prefix='/auth')


@auth.route('/register', methods=['GET', 'POST'])
def register():
    """Register new user."""
    if request.method == 'GET':
        return render_template('register.html')
    email = request.form.get('email', '').strip()
    password = request.form.get('password', '')
    name = request.form.get('name', '').strip() or None
    user, err = register_user_safe(email, password, name)
    if err:
        flash(err, 'error')
        return render_template('register.html', email=email, name=name or '')
    flash('Registration successful. Welcome!', 'success')
    return redirect(url_for('main.dashboard'))


@auth.route('/login', methods=['GET', 'POST'])
def login():
    """Log in user."""
    if request.method == 'GET':
        return render_template('login.html')
    email = request.form.get('email', '').strip()
    password = request.form.get('password', '')
    user, err = login_user_safe(email, password)
    if err:
        flash(err, 'error')
        return render_template('login.html', email=email)
    flash('Logged in successfully.', 'success')
    next_url = request.args.get('next') or url_for('main.dashboard')
    return redirect(next_url)


@auth.route('/logout', methods=['GET', 'POST'])
def logout():
    """Log out user."""
    do_logout()
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.index'))
