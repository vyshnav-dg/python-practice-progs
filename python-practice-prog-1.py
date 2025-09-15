import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="employees"
)

cursor = db.cursor()

def execute_query(q, params = None):
    try:
        cursor.execute(q, params)
    except mysql.connector.Error as e:
        print(e)
# SELECT 
execute_query("SELECT * FROM departments")
for row in cursor:
    print(*row)
# INSERT
execute_query("INSERT INTO departments (dept_no, dept_name) VALUES (%s, %s)", ("d010", "New Dept"))
db.commit()
# SELECT 
execute_query("SELECT * FROM departments")

for row in cursor:
    print(*row)
# DELETE
execute_query("DELETE FROM departments WHERE dept_no = %s", ("d010", ))
db.commit()
# BATCH
cursor.execute("SELECT * FROM salaries")

def batch_rows():
    while True:
        rows = cursor.fetchmany(size=10000)
        if not rows:
            raise StopIteration
        for row in rows:
            yield row

for row in batch_rows():
    print(*row)

cursor.close()
db.close()
