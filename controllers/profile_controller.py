from flask import render_template, request, redirect, url_for, session, flash
from models.user_model import get_user_by_id, update_profile

def profile():
    user = get_user_by_id(session['user_id'])
    return render_template('profile.html', user=user)

def update_profile_action():
    phone = request.form['phone']
    address = request.form['address']
    update_profile(session['user_id'], phone, address)
    flash("Berhasil di Update", "success")
    return redirect(url_for('profile'))
