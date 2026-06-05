from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("quotes.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS quotes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quote TEXT
    )
    """)

    conn.commit()
    conn.close()

@app.route('/')
def home():
    conn = sqlite3.connect("quotes.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM quotes ORDER BY id DESC")
    history = cur.fetchall()

    conn.close()

    return render_template("index.html", history=history)

@app.route('/generate')
def generate():

    quote = "Success comes from consistent effort."

    conn = sqlite3.connect("quotes.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO quotes (quote) VALUES (?)",
        (quote,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)