from flask import render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash
from models.user_model import get_user_by_username_admin

def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        admin = get_user_by_username_admin(username)
        if admin and check_password_hash(admin['password'], password):
            session['admin_id'] = admin['id']
            session['role'] = 'admin'
            flash("Login admin berhasil", "success")
            return redirect(url_for('admin_dashboard'))

        flash("Username atau password salah", "danger")
    return render_template('admin/login.html')

def admin_logout():
    session.clear()
    return redirect(url_for('admin_login'))
