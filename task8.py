from flask import Flask, render_template

app = Flask(__name__)


blog_posts = [
    {
        'title': 'Getting Started with Flask',
        'author': 'Thirukumaran',
        'snippet': 'A beginner\'s guide to building web applications with Flask, covering routes, templates, and more.',
        'featured': True,
        'image': 'flask_logo.png'
    },
    {
        'title': 'The Importance of CSS Grid',
        'author': 'Jane Doe',
        'snippet': 'Learn how CSS Grid can revolutionize your web layouts with its powerful two-dimensional system.',
        'featured': False,
        'image': 'css_grid.png'
    },
    {
        'title': 'Introduction to Python Generators',
        'author': 'John Smith',
        'snippet': 'Discover how generators can improve memory efficiency and code readability in your Python projects.',
        'featured': True,
        'image': 'python_logo.png'
    },
    {
        'title': 'Best Practices for RESTful APIs',
        'author': 'Thirukumaran',
        'snippet': 'A deep dive into the principles of designing clean and scalable RESTful APIs.',
        'featured': False,
        'image': 'api_logo.png'
    }
]

@app.route('/')
def home():
    return "<h1>Welcome to the Blog Reader UI!</h1><p>Read the latest <a href='/blogs'>blog posts</a>.</p>"

@app.route('/blogs')
def blogs():
    return render_template('blogs.html', blogs=blog_posts)

if __name__ == '__main__':
    app.run(debug=True)