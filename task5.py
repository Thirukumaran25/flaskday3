from flask import Flask, render_template

app = Flask(__name__)


job_listings = [
    {
        'title': 'Senior Python Developer',
        'company': 'Tech Solutions Inc.',
        'location': 'New York, NY',
        'remote': False,
        'logo': 'tech_solutions_logo.png'
    },
    {
        'title': 'Frontend Web Designer',
        'company': 'Creative Minds LLC',
        'location': 'Remote',
        'remote': True,
        'logo': 'creative_minds_logo.png'
    },
    {
        'title': 'Data Analyst Intern',
        'company': 'Data Insights Co.',
        'location': 'Chicago, IL',
        'remote': False,
        'logo': 'data_insights_logo.png'
    },
    {
        'title': 'DevOps Engineer',
        'company': 'Global Cloud Services',
        'location': 'Remote',
        'remote': True,
        'logo': 'global_cloud_logo.png'
    }
]

@app.route('/')
def home():
    return "<h1>Welcome to the Job Listings Board!</h1><p>Check out the <a href='/jobs'>job listings</a>.</p>"

@app.route('/jobs')
def jobs():
    return render_template('jobs.html', jobs=job_listings)

if __name__ == '__main__':
    app.run(debug=True)