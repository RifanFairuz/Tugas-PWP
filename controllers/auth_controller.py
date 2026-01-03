from flask import render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from models.user_model import (
    get_user_by_email, create_user
)

def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        user = get_user_by_email(email)
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['role'] = user['role']
            flash("Login berhasil", "success")
            return redirect(url_for('index'))
        flash("Email atau password salah", "danger")
    return render_template('login.html')

def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])

        if get_user_by_email(email):
            flash("Email sudah terdaftar", "danger")
            return redirect(url_for('register'))

        create_user(name, email, password)
        flash("Registrasi berhasil, silakan login", "success")
        return redirect(url_for('login'))
    return render_template('register.html')

def logout():
    session.clear()
    return redirect(url_for('login'))

def api_login():
    data = request.json
    user = get_user_by_email(data['email'])

    if user and check_password_hash(user['password'], data['password']):
        return jsonify({"message": "Login berhasil"}), 200
    return jsonify({"message": "Login gagal"}), 401
