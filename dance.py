from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("guestbook.html")

@app.route("/sign", methods=["POST"])
def guest_add():
    name = request.form["name"]
    message = request.form["message"]



    connection = sqlite3.connect("guestbook.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS guests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            message TEXT
        )
    """)

    cursor.execute("INSERT INTO guests(name, message) VALUES (?, ?)", (name, message))
    connection.commit()
    connection.close()

    return f"Guest added in Database"

@app.route("/entries")
def guest_entry():
    connnection = sqlite3.connect("guestbook.db")
    cursor = connnection.cursor()

    cursor.execute("SELECT * FROM guests")
    rows = cursor.fetchall()

    connnection.close()

    output = "<h1>Guestbook Entries</h1>"
    for row in rows:
        output += f"<p>{row}</p>"

        
    return output


if __name__ == "__main__":
    app.run(debug=True)