from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-in-production'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/menu')
def menu():
    menu_items = {
        'appetizers': [
            {'name': 'Bruschetta Platter', 'description': 'Fresh tomatoes, basil, and mozzarella on toasted bread', 'price': '$45'},
            {'name': 'Stuffed Mushrooms', 'description': 'Savory mushroom caps filled with herbs and cheese', 'price': '$50'},
            {'name': 'Caprese Skewers', 'description': 'Cherry tomatoes, mozzarella, and basil drizzled with balsamic', 'price': '$40'},
            {'name': 'Shrimp Cocktail', 'description': 'Jumbo shrimp served with zesty cocktail sauce', 'price': '$65'},
        ],
        'mains': [
            {'name': 'Grilled Chicken Breast', 'description': 'Herb-marinated chicken with seasonal vegetables', 'price': '$120'},
            {'name': 'Beef Tenderloin', 'description': 'Premium cut beef with red wine reduction', 'price': '$180'},
            {'name': 'Salmon Fillet', 'description': 'Pan-seared salmon with lemon butter sauce', 'price': '$150'},
            {'name': 'Vegetarian Lasagna', 'description': 'Layers of pasta, vegetables, and cheese', 'price': '$95'},
            {'name': 'Roasted Lamb Rack', 'description': 'Herb-crusted lamb with mint jelly', 'price': '$200'},
        ],
        'desserts': [
            {'name': 'Tiramisu', 'description': 'Classic Italian coffee-flavored dessert', 'price': '$55'},
            {'name': 'Chocolate Lava Cake', 'description': 'Warm chocolate cake with molten center', 'price': '$60'},
            {'name': 'Fruit Tart', 'description': 'Fresh seasonal fruits on vanilla custard', 'price': '$50'},
            {'name': 'Cheesecake', 'description': 'New York style with berry compote', 'price': '$55'},
        ],
        'beverages': [
            {'name': 'Fresh Lemonade', 'description': 'House-made with mint and honey', 'price': '$25'},
            {'name': 'Iced Tea Selection', 'description': 'Choice of black, green, or herbal', 'price': '$20'},
            {'name': 'Coffee & Espresso Bar', 'description': 'Premium coffee service', 'price': '$30'},
            {'name': 'Sparkling Water', 'description': 'Assorted flavored sparkling water', 'price': '$15'},
        ]
    }
    return render_template('menu.html', menu_items=menu_items)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        event_date = request.form.get('event_date')
        guests = request.form.get('guests')
        message = request.form.get('message')
        
        flash('Thank you for your inquiry! We will contact you within 24 hours.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
