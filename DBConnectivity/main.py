import psycopg2
import os

# Load credentials from environment variables (never hardcode passwords!)
connection = psycopg2.connect(
    database = os.getenv("DB_NAME", "postgres"),
    user     = os.getenv("DB_USER", "postgres"),
    password = os.getenv("DB_PASSWORD"),        # set this in your shell / .env file
    host     = os.getenv("DB_HOST", "localhost"),
    port     = os.getenv("DB_PORT", "5432")
)

cursor = connection.cursor()
print("Database connected successfully")

insert_query = """
INSERT INTO employees (id ,name, department, salary)
VALUES (%s ,%s, %s, %s)
"""

# CREATE operation
#cursor.execute(insert_query, (3, "Vedant", "Engineering", 45000)) 
#connection.commit()
#print("Record inserted successfully") 

# READ operation
select_query = "SELECT * FROM employees"
cursor.execute(select_query)
records = cursor.fetchall()

for row in records:
    print(row)

# UPDATE operation
update_query = """
UPDATE employees
SET salary = %s
WHERE name = %s
"""
cursor.execute(update_query, (55000 , "Amit"))
connection.commit()
print("Record updated successfully")

# DELETE operation
delete_query = """
DELETE FROM employees
WHERE name = %s
"""
cursor.execute(delete_query, ("Neha",))
connection.commit()
print("Record deleted successfully")
