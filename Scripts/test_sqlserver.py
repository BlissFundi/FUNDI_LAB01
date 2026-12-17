import os
import pyodbc
from dotenv import load_dotenv

load_dotenv()
connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={os.getenv('SQL_SERVER_HOST')},{os.getenv('SQL_SERVER_PORT', '1433')};"
    f"DATABASE={os.getenv('SQL_SERVER_DATABASE')};"
    f"UID={os.getenv('SQL_SERVER_USERNAME')};"
    f"PWD={os.getenv('SQL_SERVER_PASSWORD')};"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"  # certificat auto-signé en lab ; no en production
    "Connection Timeout=30;"
)
try:
    with pyodbc.connect(connection_string) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT @@VERSION")
        print("SQL Server connection successful")
        print(cursor.fetchone()[0])
except pyodbc.Error as e:
    print("SQL Server connection failed:")
    print(e)
