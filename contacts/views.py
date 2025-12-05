from . import db
from .models import Contact
from flask import Blueprint, render_template, request, flash, jsonify, redirect, url_for
from flask_login import login_required, current_user

views: object = Blueprint('views', __name__)

@views.route('/', methods=['GET', 'POST'])
@login_required
def root() -> None:
    if request.method == 'POST':
        search: str = request.form.get('search')
        searchquery: str = "%{}%".format(search)
        contacts: object = Contact.query.filter(Contact.name.like(f'%{searchquery}%')).all()
    else:
        contacts: object = Contact.query.all()

    return render_template('home.html', user=current_user, contacts=contacts)


@views.route('/add', methods=['GET', 'POST'])
@login_required
def add() -> None:
    if request.method == 'POST':
        name: str = request.form.get('name')
        street: str = request.form.get('street')
        number: str = request.form.get('number')
        zipcode: str = request.form.get('zipcode')
        city: str = request.form.get('city')
        tel: str = request.form.get('tel')
        email: str = request.form.get('email')

        contact: object = Contact(name=name, street=street, number=number, zipcode=zipcode, city=city, tel=tel, email=email)
        db.session.add(contact)
        db.session.commit()
        flash('Nieuw contact is aangemaakt.', category='success')
        return redirect(url_for('views.root'))
    
    return render_template('add.html', user=current_user)


@views.route('/edit')
@login_required
def edit() -> None:
    return render_template('home.html', user=current_user)