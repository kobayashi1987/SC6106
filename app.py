# #blockchain application

# from flask import Flask, render_template, request, redirect, url_for
# import sqlite3, datetime


# app = Flask(__name__)

# @app.route("/", methods=["GET","POST"])
# def index():
#     return(render_template("index.html"))

# @app.route("/main", methods=["GET","POST"])
# def main():
#     name = request.form.get("q")
#     t = datetime.datetime.now()
#     conn = sqlite3.connect('user.db')
#     c = conn.cursor()
#     # Insert the record
#     c.execute('INSERT INTO user (name,timestamp) VALUES(?,?)',(name,t))
#     conn.commit()
#     c.close()
#     conn.close()

#     return(render_template("main.html"))


# @app.route("/transferMoney", methods=["GET","POST"])
# def transferMoney():
#     return(render_template("transferMoney.html"))


# @app.route("/storeMoney", methods=["GET","POST"])
# def storeMoney():
#     return(render_template("storeMoney.html"))

# @app.route("/invoice", methods=["GET","POST"])
# def invoice():
#     return(render_template("invoice.html"))


# @app.route("/log", methods=["GET","POST"])
# def log():

#     conn = sqlite3.connect('user.db')
#     c = conn.cursor()
#     c.execute('''select * from user''')
#     r=""
#     for row in c:
#         print(row)
#         r = r + str(row)
#     c.close()
#     conn.close()
#     return(render_template("log.html", r=r))

# @app.route("/deleteLog", methods=["GET", "POST"])
# def deleteLog():

#     if request.method == "POST":

#         # Delete all user log data
#         user_log.clear()

#         # Return to the user log page
#         return redirect(url_for("log"), code=303)

#     # Display the deletion confirmation page
#     return render_template("delete_log.html")

# if __name__ == "__main__":
#     app.run()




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


# Run the Flask application
if __name__ == "__main__":
    app.run()