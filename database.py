import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("database.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT,
    category TEXT,
    difficulty TEXT,
    rating REAL
)
""")

# Delete old data (optional)
cursor.execute("DELETE FROM courses")

# Insert sample data
courses = [
    ("Python Basics", "Programming", "Beginner", 4.8),
    ("Flask Web Development", "Programming", "Intermediate", 4.7),
    ("Advanced Python", "Programming", "Advanced", 4.9),

    ("HTML & CSS", "Web Development", "Beginner", 4.6),
    ("JavaScript Essentials", "Web Development", "Intermediate", 4.7),
    ("React Basics", "Web Development", "Advanced", 4.8),

    ("Machine Learning Basics", "AI", "Beginner", 4.7),
    ("Deep Learning", "AI", "Advanced", 4.9),

    ("Data Analysis with Pandas", "Data Science", "Beginner", 4.8),
    ("SQL Fundamentals", "Data Science", "Beginner", 4.5)
]

cursor.executemany("""
INSERT INTO courses(course_name, category, difficulty, rating)
VALUES (?, ?, ?, ?)
""", courses)

# Save changes
conn.commit()

# Close connection
conn.close()

print("Database created successfully!")