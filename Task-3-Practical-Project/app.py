import os

from flask import Flask, render_template, url_for, request, flash, jsonify, current_app
from flask_mysqldb import MySQL
import json

app = Flask(__name__)

@app.route('/')
def landing_page():
    return render_template('landing_page.html')

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/portal_form')
def portal_form():
    return render_template('portal_form.html')

@app.route('/details')
def details():
    return render_template('details.html')

if __name__ == '__main__':
    app.run(debug=True)
