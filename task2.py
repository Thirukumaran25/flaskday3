from flask import Flask, render_template

app = Flask(__name__)


books_list = [
    {
        'title': 'The Hitchhiker\'s Guide to the Galaxy',
        'author': 'Douglas Adams',
        'cover_image': 'hitchhikers_guide.jpg'
    },
    {
        'title': 'The Lord of the Rings',
        'author': 'J.R.R. Tolkien',
        'cover_image': 'lotr.jpg'
    },
    {
        'title': 'Pride and Prejudice',
        'author': 'Jane Austen',
        'cover_image': 'pride_and_prejudice.jpg'
    }
]



@app.route('/books')
def books():
    return render_template('books.html', books=books_list)

@app.route('/')
def home():
    return "<h1>Welcome to the Online Book Showcase!</h1><p>Go to the <a href='/books'>books page</a>.</p>"

if __name__ == '__main__':
    app.run(debug=True)