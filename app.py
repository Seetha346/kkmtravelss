from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import pymysql

app = Flask(__name__, static_folder=".", static_url_path="")
CORS(app)

def db():
    con = pymysql.connect(
        host=os.environ.get("MYSQL_HOST"),
        user=os.environ.get("MYSQL_USER"),
        password=os.environ.get("MYSQL_PASSWORD"),
        database=os.environ.get("MYSQL_DB"),
        port=int(os.environ.get("MYSQL_PORT", 3306)),
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )
    return con

con = db()
with con.cursor() as cur:
    cur.execute("""
    CREATE TABLE IF NOT EXISTS bookings(
        id INT PRIMARY KEY AUTO_INCREMENT,
        name VARCHAR(100), phone VARCHAR(20), package VARCHAR(100),
        date VARCHAR(20), people VARCHAR(20), amount INT,
        payment_status VARCHAR(20) DEFAULT 'pending'
    )
    """)
@app.after_request
def cors(r):
    r.headers['Access-Control-Allow-Origin']='*'
    r.headers['Access-Control-Allow-Headers']='Content-Type,x-password'
    r.headers['Access-Control-Allow-Methods']='GET,POST,OPTIONS'
    return r

@app.route("/")
def home():
    return send_from_directory(".", "index.html")
@app.route("/api/bookings", methods=["POST"])
def add_booking():
    d = request.json
    con = db()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO bookings(name,phone,package,date,people,amount) VALUES(%s,%s,%s,%s,%s,%s)",
        (d.get("name"), d.get("phone"), (d.get("package") or (str(d.get("pickup"))+" to "+str(d.get("dest"))+" - "+str(d.get("vehicle")))), d.get("date"), (d.get("people") or 1), (d.get("amount") or 0))
    )
    con.commit()
    con.close()
    return jsonify({"message": "Booking saved"})

@app.route("/api/login", methods=["POST"])
def login():
    if request.json.get("password") == "Rajasekar@123":
        return jsonify({"message": "Login success"})
    return jsonify({"message": "Wrong password"}), 401

@app.route("/api/bookings", methods=["GET"])
def get_bookings():
    if request.headers.get("X-Password") != "Rajasekar@123":
        return jsonify({"message": "Login first"}), 401
    con = db()
    cur = con.cursor(pymysql.cursors.DictCursor)
    cur.execute("SELECT * FROM bookings ORDER BY id DESC")
    rows = cur.fetchall()
    con.close()
    return jsonify([dict(r) for r in rows])
if __name__ == "__main__":
    app.run(debug=True)
