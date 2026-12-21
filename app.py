from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3

app = Flask(__name__, static_folder=".", static_url_path="")
CORS(app)

def db():
    con = sqlite3.connect("bookings.db")
    con.row_factory = sqlite3.Row
    return con

con = db()
con.execute("""
CREATE TABLE IF NOT EXISTS bookings(
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 name TEXT, phone TEXT, package TEXT,
 date TEXT, people TEXT, amount INTEGER,
 payment_status TEXT DEFAULT 'pending'
)
""")
con.commit()
con.close()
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
    con.execute(
        "INSERT INTO bookings(name,phone,package,date,people,amount) VALUES(?,?,?,?,?,?)",
        (d.get("name"), d.get("phone"), d.get("package"), d.get("date"), d.get("people"), 500)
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
    rows = con.execute("SELECT * FROM bookings ORDER BY id DESC").fetchall()
    con.close()
    return jsonify([dict(r) for r in rows])
if __name__ == "__main__":
    app.run(debug=True)
