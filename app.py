from flask import Flask, render_template

app = Flask(__name__)


personal_data = {
    'name': 'Thirukumaran',
    'skills': ['Python', 'Flask', 'HTML', 'CSS', 'JavaScript'],
    'projects': [
        {'name': 'Personal Portfolio Website', 'description': 'A website showcasing my projects and skills.'},
        {'name': 'E-commerce Site', 'description': 'A mock e-commerce platform built with Flask.'},
        {'name': 'Blog Application', 'description': 'A simple blog with user authentication and post management.'}
    ],
    'is_available': True
}

@app.route('/')
def home():
    return render_template('home.html', data=personal_data)

@app.route('/about')
def about():
    return render_template('about.html', data=personal_data)

@app.route('/projects')
def projects():
    return render_template('projects.html', data=personal_data)

@app.route('/contact')
def contact():
    return render_template('contact.html', data=personal_data)

if __name__ == '__main__':
    app.run(debug=True)