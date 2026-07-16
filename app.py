from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_mysqldb import MySQL
import os 
from datetime import datetime 
from MySQLdb.cursors import DictCursor
from dotenv import load_dotenv

# Create the Flask application
app = Flask(__name__)
load_dotenv()

# MySQL Configuration
app.config["MYSQL_HOST"] = os.getenv("MYSQL_HOST")
app.config["MYSQL_USER"] = os.getenv("MYSQL_USER")
app.config["MYSQL_PASSWORD"] = os.getenv("MYSQL_PASSWORD")
app.config["MYSQL_DB"] = os.getenv("MYSQL_DB")
app.config["UPLOAD_FOLDER"] = os.getenv("UPLOAD_FOLDER")
 # Folder to store uploaded images  
mysql = MySQL(app)

@app.route("/test-db")
def test_db():
    try:
        cursor = mysql.connection.cursor()
        cursor.execute("SELECT DATABASE();")
        result = cursor.fetchone()
        cursor.close()

        return f"Connected successfully! Current database: {result[0]}"

    except Exception as e:
        return f"Database connection failed: {str(e)}"

# Home page route
@app.route("/")
def home():

    cursor = mysql.connection.cursor(DictCursor)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()

    return render_template(
        "index.html",
        students=students
    )


#for the portal page
@app.route("/portal")
def portal():
    return render_template("portal.html")



@app.route("/register", methods=["POST"])
def register():

    first_name = request.form["first_name"]
    middle_name = request.form["middle_name"]
    last_name = request.form["last_name"]
    email = request.form["email"]
    date_of_birth = request.form["dob"]
    gender = request.form["gender"]
    phone = request.form["phone"]
    address = request.form["address"]
    state = request.form["state"]
    lga = request.form["lga"]
    next_of_kin = request.form["next_of_kin"]
    jamb_score = request.form["jamb_score"]

    image = request.files["student_image"]
    
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"{timestamp}_{image.filename}"
    image.save(os.path.join(app.config["UPLOAD_FOLDER"],filename)) 

    cursor = mysql.connection.cursor()

    sql = """
    INSERT INTO students
    (first_name, middle_name, last_name, email, image,
    date_of_birth, gender, phone, address, state,
    lga, next_of_kin, jamb_score)
    VALUES (%s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s,
    %s, %s, %s)
    """

    values = (
        first_name,
        middle_name,
        last_name,
        email,
        filename,
        date_of_birth,
        gender,
        phone,
        address,
        state,
        lga,
        next_of_kin,
        jamb_score
    )

    cursor.execute(sql, values)

    mysql.connection.commit()

    cursor.close()

    return redirect(url_for("students"))
    

@app.route("/students")
def students():

    cursor = mysql.connection.cursor(DictCursor)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()

    return render_template(
        "students.html",
        students=students
    )

@app.route("/student/<int:student_id>")
def student_details(student_id):

    cursor = mysql.connection.cursor(DictCursor)

    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    cursor.close()

    return render_template(
        "student_details.html",
        student=student
    )

@app.route("/update-status", methods=["POST"])
def update_status():

    student_id = request.form["student_id"]
    admission_status = request.form["admission_status"]

    cursor = mysql.connection.cursor()

    cursor.execute(
        """
        UPDATE students
        SET admission_status = %s
        WHERE id = %s
        """,
        (admission_status, student_id)
    )

    mysql.connection.commit()

    cursor.close()

    return jsonify({
        "success": True,
        "message": "Admission status updated successfully."
    })

@app.after_request
def add_header(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response




# Run the application
if __name__ == "__main__":
    app.run(debug=True)