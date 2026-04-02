from flask import Flask, render_template, request, redirect, url_for
from dotenv import load_dotenv
from db import db
from models import User
import os

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route('/', methods=['GET', 'POST'])
def create():

    # Handle form submission
    if request.method == 'POST':
        firstname = request.form['firstname']
        lastname = request.form['lastname']
        email = request.form['email']
        password = request.form['password']

        user = User(first_name=firstname, last_name=lastname, email=email, password=password)
        db.session.add(user) # Add the new user to the session
        db.session.commit()  # Save the new user to the database

        return redirect(url_for('create')) # Redirect to the same page after form submission

    return render_template('create.html') # Render the form template for GET requests


    #This route is the Read operation of CRUD. It will display all the users in the database.
@app.route('/users', methods=['GET'])
def read():
    users = User.query.all()
    return render_template('users.html', users=users)



    #This route is the Update operation of CRUD. It will update the user's information based on the user id.
@app.route('/update/<int:id>', methods=['GET', 'POST']) # The route now accepts both GET and POST requests
def update(id):
    user = User.query.get_or_404(id)

    if request.method == 'POST':
        user.first_name = request.form['firstname']
        user.last_name = request.form['lastname']
        user.email = request.form['email']
        new_password = request.form.get('password', '').strip()
        if new_password:
            user.password = new_password

        db.session.commit() # Save the changes to the database
        return redirect(url_for('read')) # Redirect to the users list after updating

    return render_template('edit.html', user=user)


    #This route is the Delete operation of CRUD. It will delete the user from the database based on the user id.
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    return redirect(url_for('read'))

if __name__ == '__main__':
    app.run(debug=True)