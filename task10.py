from flask import Flask, render_template

app = Flask(__name__)


products_data = [
    {
        'name': 'Wireless Headphones',
        'price': 49.99,
        'in_stock': True,
        'image': 'headphones.jpg'
    },
    {
        'name': 'Smartwatch',
        'price': 199.50,
        'in_stock': True,
        'image': 'smartwatch.jpg'
    },
    {
        'name': 'Mechanical Keyboard',
        'price': 120.00,
        'in_stock': False,
        'image': 'keyboard.jpg'
    },
    {
        'name': 'Portable Speaker',
        'price': 75.00,
        'in_stock': True,
        'image': 'speaker.jpg'
    },
    {
        'name': 'Gaming Mouse',
        'price': 55.99,
        'in_stock': True,
        'image': 'mouse.jpg'
    },
    {
        'name': 'Webcam',
        'price': 35.00,
        'in_stock': False,
        'image': 'webcam.jpg'
    }
]

@app.route('/')
def home():
    return "<h1>Welcome to Our Online Store!</h1><p>Browse our <a href='/products'>products</a>.</p>"

@app.route('/products')
def products():
    return render_template('products.html', products=products_data)

if __name__ == '__main__':
    app.run(debug=True)