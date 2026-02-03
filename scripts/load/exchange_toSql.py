import pandas as pd
import pyodbc
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env.db"))

def main():
    df = pd.read_csv(r"C:\Users\user\Desktop\python projects\finance_etl\data\processed_csv\processed_exchangerate.csv")

    conn = pyodbc.connect(
        f"DRIVER={{{os.getenv('DB_DRIVER')}}};"
        f"SERVER={os.getenv('DB_SERVER')};"
        f"DATABASE={os.getenv('DB_NAME')};"
        f"UID={os.getenv('DB_USER')};"
        f"PWD={os.getenv('DB_PASSWORD')};"
    )

    cursor = conn.cursor()
    cursor.execute("DELETE FROM Exchangerate")
    conn.commit()

    for _, row in df.iterrows():
        cursor.execute(
            """
            INSERT INTO Exchangerate (Currency, Rate)
            VALUES (?, ?)
            """,
            row["Currency"],
            row["Rate"]
        )

    conn.commit()
    cursor.close()
    conn.close()

if __name__ == "__main__":
    main()
