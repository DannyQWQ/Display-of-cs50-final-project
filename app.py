from flask import Flask, render_template, request, redirect, url_for, session, g
import random
import sqlite3

app = Flask(__name__)
app.config["SECRET_KEY"] = "key"
app.config["TEMPLATES_AUTO_RELOAD"] = True

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect('data.db')
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()

def new_game():
    session['lst'] = []
    db = get_db()
    db.execute("DROP TABLE IF EXISTS his")
    db.execute("CREATE TABLE his (tries TEXT, a INTEGER, b INTEGER)")
    while len(session['lst']) != 4:
        i = random.randint(1, 9)
        if i not in session['lst']:
            session['lst'].append(i)
            print(i)
    db.commit()

@app.route("/", methods=["GET", "POST"])
def index():
    if 'lst' not in session:
        new_game()
    db = get_db()
    if request.method == "POST":
        tries = request.form.get("tries")
        if not tries.isdigit() or len(tries) != 4:
            his = db.execute("SELECT * FROM his").fetchall()
            return render_template("game.html", guess='f', his=his)
        a = 0
        b = 0
        for i in range(4):
            if session['lst'][i] == int(tries[i]):
                a += 1
            elif int(tries[i]) in session['lst']:
                b += 1
        db.execute("INSERT INTO his (tries, a, b) VALUES (?, ?, ?)", (tries, a, b))
        db.commit()
        his = db.execute("SELECT * FROM his").fetchall()
        if a == 4:
            return render_template("game.html", guess='t', his=his)
        else:
            return render_template("game.html", guess='f', his=his)
    else:
        his = db.execute("SELECT * FROM his").fetchall()
        return render_template("game.html", guess='f', his=his)

@app.route("/new_game", methods=["POST"])
def new_game_route():
    new_game()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)
