from werkzeug.security import generate_password_hash
from database import get_connection

connection = get_connection()
cursor = connection.cursor()

new_password_hash = generate_password_hash("har123")

cursor.execute(
    "UPDATE students SET password_hash = ? WHERE username = ?",
    (new_password_hash, "student123")
)

connection.commit()

if cursor.rowcount > 0:
    print("Password updated successfully!")
else:
    print("Student account not found.")

connection.close()