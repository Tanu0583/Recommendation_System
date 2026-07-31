from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Recommendation Page
@app.route('/recommend', methods=['POST'])
def recommend():

    category = request.form['category']
    difficulty = request.form['difficulty']

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT course_name, rating
    FROM courses
    WHERE category=? AND difficulty=?
    """, (category, difficulty))

    courses = cursor.fetchall()

    conn.close()

    return render_template(
        "result.html",
        courses=courses,
        category=category,
        difficulty=difficulty
    )

if __name__ == "__main__":
    app.run(debug=True)