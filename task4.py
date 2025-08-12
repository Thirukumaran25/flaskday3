from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def weather():
    weather_data = {
        'city': 'Salem, TN',
        'temperature': 32,
        'condition': 'Sunny',
        'icon': 'sun.png',
        'forecast': [
            {'day': 'Mon', 'temp': 28},
            {'day': 'Tue', 'temp': 29},
            {'day': 'Wed', 'temp': 32},
            {'day': 'Thu', 'temp': 30},
            {'day': 'Fri', 'temp': 31}
        ]
    }
    return render_template('weather.html', weather=weather_data)

if __name__ == '__main__':
    app.run(debug=True)