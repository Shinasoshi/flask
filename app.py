from flask import Flask, render_template, request, redirect, url_for
import sqlite3
db = sqlite3.connect('movies.db')
cursor = db.cursor()

def listMovies():
    db = sqlite3.connect('movies.db')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM movies')
    for row in cursor:
        return '{0}, {1}, {2}'.format(row[1], row[2], row[3])

def addMovie(title, year, actors):
    cursor.execute(f'INSERT INTO movies (title, year, actors) VALUES ("{title}",{year},"{actors}")')
    db.commit()

def findMovie(key):
    cursor.execute('SELECT * FROM movies WHERE title LIKE ? OR actors LIKE ?', ("%"+key+"%", "%"+key+"%"))
    # cursor.execute(f'SELECT * FROM movies WHERE title LIKE "%{key}%" OR actors LIKE "%{key}%"') - niebezpieczne, bo SQLInjection
    for row in cursor:
        print('{0}, {1}, {2}'.format(row[1], row[2], row[3]))

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():  # put application's code here
    db = sqlite3.connect('movies.db')
    cursor = db.cursor()
    if  request.method == 'POST':
        movies_to_remove_ids = request.form.getlist('movieToRemove')
        ids = ",".join(map(str, movies_to_remove_ids))
        cursor.execute(f'DELETE FROM movies WHERE id IN ({ids})')
        db.commit()

        return redirect(url_for('home'))
    cursor.execute('SELECT * FROM movies')
    return render_template('home.html', movies = cursor)

@app.route('/addMovie', methods=['GET', 'POST'])
def add_movie():
    if  request.method == 'POST':
        movieTitle = request.form.get('title')
        movieYear = request.form.get('year')
        movieActors = request.form.get('actors')

        db = sqlite3.connect('movies.db')
        cursor = db.cursor()
        cursor.execute(f'INSERT INTO movies (title, year, actors) VALUES ("{movieTitle}",{movieYear},"{movieActors}")')
        db.commit()

        return redirect(url_for('home'))
    return render_template('add.html')

if __name__ == '__main__':
    app.run()

