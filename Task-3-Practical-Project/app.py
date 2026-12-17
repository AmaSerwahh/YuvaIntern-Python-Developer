import os
from dotenv import load_dotenv
from flask import Flask, render_template, url_for, request, flash, redirect
from flask_mysqldb import MySQL

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv('FLASK_SECRET_KEY')
app.config['MYSQL_HOST'] = os.getenv('MYSQL_HOST')
app.config['MYSQL_PORT'] = int(os.getenv('MYSQL_PORT'))
app.config['MYSQL_USER'] = os.getenv('MYSQL_USER')
app.config['MYSQL_PASSWORD'] = os.getenv('MYSQL_PASSWORD')
app.config['MYSQL_DB'] = os.getenv('MYSQL_DB')
app.config['MYSQL_CURSORCLASS'] = 'DictCursor' # Returns rows as dictionaries instead of tuples

mysql = MySQL(app)

@app.route('/')
def landing_page():
    return render_template('landing_page.html')

@app.route('/portal_form', methods=['GET', 'POST'])
def portal_form():
    if request.method == 'POST':
        first_name = request.form['first_name']
        middle_name = request.form['middle_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        score = request.form['score']
        dob = request.form['dob']
        email = request.form['email']
        phone = request.form['phone']
        state = request.form['state']
        local_government = request.form['local_government']

        name = f"{first_name} {middle_name} {last_name}"
        image = request.files.get('upload')
        if not image or not image.filename:
            flash('Please select an image', 'flash_error')
            return redirect(url_for('portal_form'))

        upload_name = os.path.basename(image.filename.replace('\\', '/'))
        extension = os.path.splitext(upload_name)[1].lower()
        if extension not in {'.jpg', '.jpeg', '.png', '.gif', '.webp'}:
            flash('Please upload a JPG, PNG, GIF, or WEBP image', 'flash_error')
            return redirect(url_for('portal_form'))

        cur = mysql.connection.cursor()
        filepath = None
        try:
            cur.execute("insert into records(name, gender, score, date_of_birth, email, phone_number, state, local_government) values (%s, %s, %s, %s, %s, %s, %s, %s)", (name, gender, score, dob, email, phone, state, local_government))
            record_id = cur.lastrowid
            image_filename = f"{record_id}{extension}"
            upload_dir = os.path.join(app.static_folder, 'student_uploads')
            os.makedirs(upload_dir, exist_ok=True)
            filepath = os.path.join(upload_dir, image_filename)
            image.save(filepath)
            cur.execute("UPDATE records SET image_filename = %s WHERE id = %s", (image_filename, record_id))
            mysql.connection.commit()
        except Exception:
            mysql.connection.rollback()
            if filepath and os.path.isfile(filepath):
                os.remove(filepath)
            raise
        finally:
            cur.close()

        flash('Image and student record successfully added', 'flash_success')
        return redirect(url_for('index'))

    return render_template('portal_form.html')

@app.route('/index')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM records")
    records = cur.fetchall()
    cur.close()

    return render_template('index.html', records=records)

@app.route('/details/<int:record_id>')
def details(record_id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM records WHERE id = %s", (record_id,))
    record = cur.fetchone()
    cur.close()

    if record is None:
        return "Student not found", 404

    return render_template('details.html', record=record)

if __name__ == '__main__':
    app.run(debug=True)
