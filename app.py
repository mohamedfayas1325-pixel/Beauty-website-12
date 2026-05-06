from app import create_app, db
from app.models import User, Product, Order, OrderItem
from flask import current_app
import os

app = create_app()

def init_db():
    with app.app_context():
        db.create_all()
        
        # Create admin user if not exists
        admin = User.query.filter_by(username='Mohamed payas').first()
        if not admin:
            admin = User(
                username='Mohamed payas',
                email='mohamed@beauty.com',
                is_admin=True
            )
            admin.set_password('Fayas1331')
            db.session.add(admin)
            db.session.commit()
        
        # Add sample products if database is empty
        if Product.query.count() == 0:
            sample_products = [
                {
                    'name': 'Rose Petal Serum',
                    'description': 'Luxurious serum with rose extract for glowing skin',
                    'price': 45.99,
                    'category': 'Skincare',
                    'stock': 50,
                    'image_url': '/static/images/product1.jpg'
                },
                {
                    'name': 'Velvet Lipstick',
                    'description': 'Rich, long-lasting lipstick with velvet finish',
                    'price': 28.50,
                    'category': 'Makeup',
                    'stock': 30,
                    'image_url': '/static/images/product2.jpg'
                },
                {
                    'name': 'Rose Gold Eyeshadow Palette',
                    'description': 'Stunning rose gold shades for any occasion',
                    'price': 52.00,
                    'category': 'Makeup',
                    'stock': 25,
                    'image_url': '/static/images/product3.jpg'
                },
                {
                    'name': 'Hydrating Face Mask',
                    'description': 'Deep hydration mask with rose water and hyaluronic acid',
                    'price': 18.99,
                    'category': 'Skincare',
                    'stock': 40,
                    'image_url': '/static/images/product4.jpg'
                },
                {
                    'name': 'Soft Rose Blush',
                    'description': 'Natural-looking blush with soft rose tint',
                    'price': 22.00,
                    'category': 'Makeup',
                    'stock': 35,
                    'image_url': '/static/images/product5.jpg'
                },
                {
                    'name': 'Rose Scented Body Lotion',
                    'description': 'Moisturizing body lotion with delicate rose fragrance',
                    'price': 24.99,
                    'category': 'Body Care',
                    'stock': 45,
                    'image_url': '/static/images/product6.jpg'
                }
            ]
            
            for product_data in sample_products:
                product = Product(**product_data)
                db.session.add(product)
            
            db.session.commit()

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
