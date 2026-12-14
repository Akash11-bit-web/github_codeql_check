
import sqlite3
from flask import Flask, request

app = Flask(__name__)

@app.route("/user")
def get_user():

    username = request.args.get("username")

    connection = sqlite3.connect("users.db")

    # Intentionally vulnerable SQL query
    query = f"SELECT * FROM users WHERE username = '{username}'"

    result = connection.execute(query)

    return str(result.fetchall())
#
#
