from flask import Flask, render_template

app = Flask(__name__)


team_members = [
    {
        'name': 'Thirukumaran',
        'role': 'Team Lead',
        'photo': 'thirukumaran.jpg',
        'is_lead': True
    },
    {
        'name': 'Jane Doe',
        'role': 'Software Developer',
        'photo': 'jane_doe.jpg',
        'is_lead': False
    },
    {
        'name': 'John Smith',
        'role': 'UI/UX Designer',
        'photo': 'john_smith.jpg',
        'is_lead': False
    },
    {
        'name': 'Emily White',
        'role': 'Project Manager',
        'photo': 'emily_white.jpg',
        'is_lead': False
    }
]

@app.route('/')
def home():
    return "<h1>Welcome to our Company!</h1><p>Meet our <a href='/team'>team members</a>.</p>"

@app.route('/team')
def team():
    return render_template('team.html', team=team_members)

if __name__ == '__main__':
    app.run(debug=True)