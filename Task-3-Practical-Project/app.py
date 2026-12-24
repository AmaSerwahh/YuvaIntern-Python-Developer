import os
from dotenv import load_dotenv
from flask import Flask, render_template, url_for, request, flash, redirect
import psycopg2
from psycopg2.extras import RealDictCursor

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv('FLASK_SECRET_KEY')

DATABASE_URL = os.getenv('DATABASE_URL')


def get_db_connection():
    return psycopg2.connect(
        DATABASE_URL,
        cursor_factory=RealDictCursor
    )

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

        upload_name = os.path.basename(
            image.filename.replace('\\', '/')
        )

        extension = os.path.splitext(upload_name)[1].lower()

        if extension not in {'.jpg', '.jpeg', '.png', '.gif', '.webp'}:
            flash('Please upload a JPG, PNG, GIF, or WEBP image', 'flash_error')
            return redirect(url_for('portal_form'))

        conn = get_db_connection()
        cur = conn.cursor()

        filepath = None

        try:
            cur.execute("""
                INSERT INTO records
                (name, gender, score, date_of_birth, email,
                phone_number, state, local_government)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id
            """, (name, gender, score, dob, email, phone, state, local_government))

            record_id = cur.fetchone()['id']

            image_filename = f"{record_id}{extension}"

            upload_dir = os.path.join(
                app.static_folder, 'student_uploads'
            )

            os.makedirs(upload_dir, exist_ok=True)

            filepath = os.path.join(upload_dir, image_filename)

            image.save(filepath)

            cur.execute(
                "UPDATE records SET image_filename = %s WHERE id = %s",
                (image_filename, record_id)
            )

            conn.commit()

        except Exception:
            conn.rollback()

            if filepath and os.path.isfile(filepath):
                os.remove(filepath)

            raise

        finally:
            cur.close()
            conn.close()

        flash('Image and student record successfully added', 'flash_success')

        return redirect(url_for('index'))

    return render_template('portal_form.html')

@app.route('/index')
def index():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM records")
    records = cur.fetchall()

    cur.close()
    conn.close()

    return render_template('index.html', records=records)

@app.route('/details/<int:record_id>')
def details(record_id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM records WHERE id = %s", (record_id,))
    record = cur.fetchone()

    cur.close()
    conn.close()

    if record is None:
        return "Student not found", 404

    return render_template('details.html', record=record)

if __name__ == '__main__':
    app.run(debug=True)
