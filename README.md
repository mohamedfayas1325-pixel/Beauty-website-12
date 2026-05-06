# Beauty E-Commerce Website

A full-stack responsive beauty e-commerce website built with Flask, featuring a modern UI with soft rose theme, Three.js animations, and comprehensive admin panel.

## Features

### Frontend
- **Responsive Design**: Mobile and desktop optimized
- **Modern UI**: Soft rose (#f8c8dc) and white theme
- **3D Animation**: Three.js rotating cosmetic object on homepage
- **Product Grid**: Image, name, price, add-to-cart functionality
- **Shopping Cart**: Full cart management with quantity updates
- **Checkout**: Complete order processing
- **User Authentication**: Login and registration pages

### Backend
- **Flask Framework**: RESTful API architecture
- **SQLite Database**: Users, products, and orders tables
- **Security**: Hashed passwords with Werkzeug
- **Session Management**: Flask-Login integration

### Admin Panel
- **Dashboard**: Overview of products, orders, and users
- **Product Management**: Add, edit, delete products with image upload
- **Order Management**: View and update order status
- **User Management**: Admin role assignment
- **Authentication**: Admin-only access control

## Technology Stack

- **Backend**: Python Flask, SQLAlchemy, Flask-Login
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Database**: SQLite
- **3D Graphics**: Three.js
- **Icons**: Font Awesome

## Project Structure

```
beauty website/
├── app/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── product.py
│   │   └── order.py
│   └── routes/
│       ├── __init__.py
│       ├── auth.py
│       ├── main.py
│       ├── admin.py
│       └── api.py
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── products.html
│   ├── product_detail.html
│   ├── cart.html
│   ├── checkout.html
│   ├── login.html
│   ├── register.html
│   ├── orders.html
│   ├── profile.html
│   └── admin/
│       ├── base.html
│       ├── dashboard.html
│       ├── products.html
│       ├── add_product.html
│       ├── edit_product.html
│       ├── orders.html
│       ├── order_detail.html
│       └── users.html
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── uploads/
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or extract the project files**
   ```bash
   cd "beauty website"
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the website**
   - Open your browser and go to: `http://localhost:5000`
   - Admin login: Username: `admin`, Password: `admin123`

## Default Admin Account

- **Username**: admin
- **Email**: admin@beauty.com
- **Password**: admin123

## Usage Guide

### For Customers

1. **Registration/Login**
   - Click "Register" to create an account
   - Use "Login" to access existing account

2. **Shopping**
   - Browse products on homepage or products page
   - Filter products by category
   - View product details and add to cart

3. **Cart Management**
   - Adjust quantities in cart
   - Remove items from cart
   - Proceed to checkout

4. **Checkout**
   - Enter shipping information
   - Place order
   - View order history

### For Administrators

1. **Access Admin Panel**
   - Login with admin credentials
   - Click on username dropdown → "Admin Panel"

2. **Product Management**
   - Add new products with images
   - Edit existing product information
   - Update stock levels
   - Delete products

3. **Order Management**
   - View all customer orders
   - Update order status (pending → processing → shipped → delivered)
   - View order details and shipping information

4. **User Management**
   - View all registered users
   - Assign/remove admin privileges
   - Monitor user activity

## API Endpoints

### Products
- `GET /api/products` - Get all products
- `GET /api/products/<id>` - Get specific product
- `POST /api/products` - Create product (admin only)
- `PUT /api/products/<id>` - Update product (admin only)
- `DELETE /api/products/<id>` - Delete product (admin only)

### Orders
- `GET /api/orders` - Get orders (admin or own orders)
- `GET /api/orders/<id>` - Get specific order

### Categories
- `GET /api/categories` - Get product categories

### Cart
- `POST /add_to_cart` - Add item to cart
- `POST /update_cart` - Update cart quantity
- `GET /api/cart/count` - Get cart item count

## Database Schema

### Users Table
- id (Primary Key)
- username (Unique)
- email (Unique)
- password_hash
- is_admin (Boolean)
- created_at

### Products Table
- id (Primary Key)
- name
- description
- price
- image_url
- category
- stock
- created_at
- is_active (Boolean)

### Orders Table
- id (Primary Key)
- user_id (Foreign Key)
- total_amount
- status (pending/processing/shipped/delivered)
- created_at
- shipping_address

### Order Items Table
- id (Primary Key)
- order_id (Foreign Key)
- product_id (Foreign Key)
- quantity
- price

## Customization

### Theme Colors
Edit `static/css/style.css` to modify the color scheme:
- `--pink-primary: #f8c8dc` (Main rose color)
- `--pink-secondary: #f5b8d0` (Hover color)
- `--pink-accent: #e8a9c1` (Accent color)

### Adding New Products
1. Access admin panel
2. Go to "Products" → "Add Product"
3. Fill in product details
4. Upload product image (optional)
5. Set stock quantity
6. Save product

### Configuration
Edit `config.py` to modify:
- Secret key
- Database URL
- Upload folder path
- Maximum file upload size

## Troubleshooting

### Common Issues

1. **Database not creating**
   - Ensure the app.py file is run directly (not imported)
   - Check file permissions for the project directory

2. **Images not displaying**
   - Verify images are in the correct folder (`static/uploads/`)
   - Check file paths in the database

3. **Cart not working**
   - Ensure session is properly configured
   - Check browser cookie settings

4. **Admin panel access denied**
   - Verify user has `is_admin` set to `True` in database
   - Check login credentials

### Debug Mode
The application runs in debug mode by default. To disable:
```python
# In app.py
app.run(debug=False, host='0.0.0.0', port=5000)
```

## Security Notes

- Passwords are hashed using Werkzeug's security functions
- Admin routes require authentication and admin privileges
- File uploads are limited to 16MB
- SQL injection protection via SQLAlchemy ORM
- CSRF protection should be added for production

## Production Deployment

For production deployment:

1. **Environment Variables**
   ```bash
   export SECRET_KEY='your-secret-key'
   export DATABASE_URL='sqlite:///production.db'
   ```

2. **Disable Debug Mode**
   ```python
   app.run(debug=False)
   ```

3. **Use Production WSGI Server**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

4. **Static File Serving**
   - Configure nginx or Apache to serve static files
   - Enable HTTPS for secure connections

## License

This project is for educational purposes. Feel free to modify and use as needed.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure proper file permissions
4. Check browser console for JavaScript errors
