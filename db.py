import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Bhagya@0903",   # ⚠️ change if needed
        database="budget_db"
    )