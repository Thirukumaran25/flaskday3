from flask import Flask, render_template

app = Flask(__name__)

# Sample movie data
movie_data = [
    {
        'title': 'The Grand Budapest Hotel',
        'poster': 'grand_budapest_hotel.jpg',
        'rating': 4.5,
        'is_new': False
    },
    {
        'title': 'Oppenheimer',
        'poster': 'oppenheimer.jpg',
        'rating': 5.0,
        'is_new': True
    },
    {
        'title': 'Barbie',
        'poster': 'barbie.jpg',
        'rating': 4.0,
        'is_new': True
    },
    {
        'title': 'Inception',
        'poster': 'inception.jpg',
        'rating': 4.8,
        'is_new': False
    }
]

@app.route('/')
def home():
    return "<h1>Welcome to the Movie Recommendation Page!</h1><p>Check out our <a href='/movies'>movie recommendations</a>.</p>"

@app.route('/movies')
def movies():
    return render_template('movies.html', movies=movie_data)

if __name__ == '__main__':
    app.run(debug=True)