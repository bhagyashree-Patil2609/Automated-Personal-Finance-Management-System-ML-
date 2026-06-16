from fastapi import FastAPI
from db import get_connection

app = FastAPI()

@app.post("/save")
def save_data(data: dict):

    conn = get_connection()
    cursor = conn.cursor()

    total = (
        data["rent"] + data["bills"] + data["food"] +
        data["travel"] + data["shopping"] +
        data["entertainment"] + data["other_exp"] + data["emi"]
    )

    savings = data["income"] - total

    query = """
    INSERT INTO expenses 
    (month, income, rent, bills, food, travel, shopping, entertainment, other_exp, emi, total_expense, savings)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(query, (
        data["month"], data["income"], data["rent"], data["bills"],
        data["food"], data["travel"], data["shopping"],
        data["entertainment"], data["other_exp"], data["emi"],
        total, savings
    ))

    conn.commit()
    conn.close()

    return {
        "message": "Saved successfully",
        "total_expense": total,
        "savings": savings
    }


@app.get("/data")
def get_data():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM expenses ORDER BY id")
    data = cursor.fetchall()

    conn.close()

    return data