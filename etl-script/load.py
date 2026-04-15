# import mysql.connector

# def load_to_mysql(df, table_name):
#     conn = mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="mysql123",
#         database="ecomm-bi"
#     )

#     cursor = conn.cursor()

#     for _, row in df.iterrows():
#         # simplified insert (you can optimize later)
#         pass

#     conn.commit()
#     conn.close()

import mysql.connector
from mysql.connector import Error
import logging


def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="mysql123",
            database="ecomm-bi"
        )
        return conn
    except Error as e:
        logging.error(f"Database connection failed: {e}")
        return None


def load_to_mysql(df, table_name):
    conn = get_connection()
    
    if conn is None:
        print("Connection failed")
        return

    cursor = conn.cursor()

    try:
        # Column names
        cols = ", ".join(df.columns)
        
        # Placeholders
        placeholders = ", ".join(["%s"] * len(df.columns))

        # ON DUPLICATE KEY UPDATE (avoids duplicate crash)
        update_clause = ", ".join([f"{col}=VALUES({col})" for col in df.columns])

        query = f"""
        INSERT INTO {table_name} ({cols})
        VALUES ({placeholders})
        ON DUPLICATE KEY UPDATE {update_clause}
        """

        # Convert dataframe to list of tuples
        data = [tuple(row) for row in df.to_numpy()]

        # Bulk insert
        cursor.executemany(query, data)

        conn.commit()

        logging.info(f"{len(data)} records inserted into {table_name}")
        print(f"✅ {len(data)} records inserted into {table_name}")

    except Error as e:
        logging.error(f"Error inserting into {table_name}: {e}")
        print(f"❌ Error: {e}")

    finally:
        cursor.close()
        conn.close()