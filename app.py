import sqlite3


def find_user(conn, name):
    # BAD: the user's input is pasted straight into the SQL
    return conn.execute(f"SELECT * FROM users WHERE name = '{name}'").fetchall()


def calculate(expression):
    # BAD: runs whatever the user types as Python code
    return eval(expression)
