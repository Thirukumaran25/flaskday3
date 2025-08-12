from flask import Flask, render_template

app = Flask(__name__)

menu_data = {
    'starters': [
        {'name': 'Soup of the Day', 'price': 5.99, 'image': 'soup.jpg', 'available': True},
        {'name': 'Bruschetta', 'price': 7.50, 'image': 'bruschetta.jpg', 'available': True},
        {'name': 'Garlic Bread', 'price': 4.00, 'image': 'garlic_bread.jpg', 'available': False}
    ],
    'main_courses': [
        {'name': 'Grilled Salmon', 'price': 18.00, 'image': 'grilled_salmon.jpg', 'available': True},
        {'name': 'Chicken Parmesan', 'price': 16.50, 'image': 'chicken_parmesan.jpg', 'available': True},
        {'name': 'Vegetable Lasagna', 'price': 14.00, 'image': 'lasagna.jpg', 'available': True}
    ],
    'desserts': [
        {'name': 'Chocolate Lava Cake', 'price': 8.00, 'image': 'lava_cake.jpg', 'available': True},
        {'name': 'Cheesecake', 'price': 7.50, 'image': 'cheesecake.jpg', 'available': False},
        {'name': 'Tiramisu', 'price': 9.00, 'image': 'tiramisu.jpg', 'available': True}
    ]
}

@app.route('/')
def home():
    return "<h1>Welcome to Our Restaurant!</h1><p>Check out the <a href='/menu'>full menu</a>.</p>"

@app.route('/menu')
def menu():
    return render_template('menu.html', menu=menu_data)

if __name__ == '__main__':
    app.run(debug=True)