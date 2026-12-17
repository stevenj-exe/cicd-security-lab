import ast
import sqlite3


def find_user(conn, name):
    # FIXED: the ? placeholder keeps the input as data, never as SQL
    return conn.execute("SELECT * FROM users WHERE name = ?", (name,)).fetchall()


def calculate(expression):
    # FIXED: literal_eval accepts plain values like numbers and lists, never code
    return ast.literal_eval(expression)
