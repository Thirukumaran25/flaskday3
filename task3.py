from flask import Flask, render_template

app = Flask(__name__)

def calculate_grade(marks):
    """Calculates the grade based on average marks."""
    total_marks = sum(marks.values())
    total_subjects = len(marks)
    if total_subjects == 0:
        return 'N/A'
    
    percentage = (total_marks / (total_subjects * 100)) * 100
    
    if percentage >= 90:
        return 'A'
    elif percentage >= 75:
        return 'B'
    else:
        return 'C'

@app.route('/')
def result():
    student_data = {
        'name': 'Thirukumaran',
        'marks': {
            'Physics': 95,
            'Chemistry': 88,
            'Math': 92,
            'Computer Science': 98
        }
    }
    
    student_data['grade'] = calculate_grade(student_data['marks'])
    
    return render_template('result.html', student=student_data)

if __name__ == '__main__':
    app.run(debug=True)