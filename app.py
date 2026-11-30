
# Blockchain application

from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import datetime
from contextlib import closing

app = Flask(__name__)

DATABASE = "user.db"


# Home page
@app.route("/", methods=["GET", "POST"])
def index():
    return render_template("index.html")


# Main page
@app.route("/main", methods=["GET", "POST"])
def main():

    name = request.form.get("q")

    # Only insert a record when a valid name is submitted
    if name and name.strip():

        t = datetime.datetime.now().isoformat(sep=" ")

        with closing(sqlite3.connect(DATABASE)) as conn:

            conn.execute(
                "INSERT INTO user (name, timestamp) VALUES (?, ?)",
                (name.strip(), t)
            )

            conn.commit()

    return render_template("main.html")


# Transfer Money page
@app.route("/transferMoney", methods=["GET", "POST"])
def transferMoney():
    return render_template("transferMoney.html")


# Store Money page
@app.route("/storeMoney", methods=["GET", "POST"])
def storeMoney():
    return render_template("storeMoney.html")


# Invoice page
@app.route("/invoice", methods=["GET", "POST"])
def invoice():
    return render_template("invoice.html")


# Display user logs
@app.route("/log", methods=["GET", "POST"])
def log():

    with closing(sqlite3.connect(DATABASE)) as conn:

        c = conn.cursor()

        c.execute("SELECT * FROM user")

        r = c.fetchall()

    return render_template("log.html", r=r)


# Delete user logs
@app.route("/deleteLog", methods=["GET", "POST"])
def deleteLog():

    if request.method == "POST":

        with closing(sqlite3.connect(DATABASE)) as conn:

            # Delete all records from the user table
            conn.execute("DELETE FROM user")

            # Commit the deletion to the database
            conn.commit()

        # Redirect to the updated log page
        return redirect(url_for("log"), code=303)

    # Display the deletion confirmation page
    return render_template("delete_log.html")

# Voting page
@app.route("/vote", methods=["GET", "POST"])
def vote():
    return render_template("vote.html")


# Run the Flask application
if __name__ == "__main__":
    app.run()