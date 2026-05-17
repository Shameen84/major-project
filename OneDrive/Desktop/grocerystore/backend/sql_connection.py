import mysql.connector

def get_sql_connection():
    try:
        connection = mysql.connector.connect(
            host='127.0.0.1',           # or '127.0.0.1'
            user='root',                # replace with your MySQL username
            password='shameen156',      #replace with your MySQL password
            database='gs'               # replace with your database name
        )

        if connection.is_connected():
            print("MySQL connection established successfully.")
            return connection
        else:
            print("MySQL connection failed.")
            return None

    except mysql.connector.Error as err:
        print("Database connection error:", err)
        return None
