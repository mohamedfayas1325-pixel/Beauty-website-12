from flask import Blueprint, render_template, request, jsonify, session
from flask_login import login_required, current_user
from app import db
from app.models.product import Product
from app.models.order import Order, OrderItem
import json

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def home():
    products = Product.query.filter_by(is_active=True).limit(8).all()
    return render_template('home.html', products=products)

@main_bp.route('/products')
def products():
    category = request.args.get('category')
    query = Product.query.filter_by(is_active=True)
    
    if category:
        query = query.filter_by(category=category)
    
    products = query.all()
    categories = db.session.query(Product.category).filter_by(is_active=True).distinct().all()
    categories = [cat[0] for cat in categories if cat[0]]
    
    return render_template('products.html', products=products, categories=categories, selected_category=category)

@main_bp.route('/product/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    # Get related products (same category, excluding current product)
    related_products = []
    if product.category:
        related_products = Product.query.filter(
            Product.category == product.category,
            Product.id != product.id,
            Product.is_active == True
        ).limit(4).all()
    return render_template('product_detail.html', product=product, related_products=related_products)

@main_bp.route('/cart')
@login_required
def cart():
    cart_items = session.get('cart', {})
    cart_products = []
    total = 0
    
    for product_id, quantity in cart_items.items():
        product = Product.query.get(int(product_id))
        if product:
            cart_products.append({
                'product': product,
                'quantity': quantity,
                'subtotal': product.price * quantity
            })
            total += product.price * quantity
    
    return render_template('cart.html', cart_items=cart_products, total=total)

@main_bp.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    
    product = Product.query.get_or_404(product_id)
    
    if product.stock < quantity:
        return jsonify({'error': 'Not enough stock available'}), 400
    
    cart = session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + quantity
    session['cart'] = cart
    
    return jsonify({'message': 'Product added to cart', 'cart_count': sum(cart.values())})

@main_bp.route('/update_cart', methods=['POST'])
def update_cart():
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity', 0)
    
    cart = session.get('cart', {})
    
    if quantity <= 0:
        cart.pop(str(product_id), None)
    else:
        product = Product.query.get_or_404(product_id)
        if product.stock < quantity:
            return jsonify({'error': 'Not enough stock available'}), 400
        cart[str(product_id)] = quantity
    
    session['cart'] = cart
    return jsonify({'message': 'Cart updated', 'cart_count': sum(cart.values())})

@main_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    cart_items = session.get('cart', {})
    
    if not cart_items:
        return redirect(url_for('main.cart'))
    
    if request.method == 'POST':
        data = request.get_json()
        shipping_address = data.get('shipping_address')
        
        if not shipping_address:
            return jsonify({'error': 'Shipping address is required'}), 400
        
        # Calculate total
        total = 0
        order_items = []
        
        for product_id, quantity in cart_items.items():
            product = Product.query.get(int(product_id))
            if product and product.stock >= quantity:
                total += product.price * quantity
                order_items.append({
                    'product_id': product.id,
                    'quantity': quantity,
                    'price': product.price
                })
                product.stock -= quantity
            else:
                return jsonify({'error': f'Product {product.name} is out of stock'}), 400
        
        # Create order
        order = Order(
            user_id=current_user.id,
            total_amount=total,
            shipping_address=shipping_address
        )
        db.session.add(order)
        db.session.commit()
        
        # Add order items
        for item_data in order_items:
            order_item = OrderItem(
                order_id=order.id,
                **item_data
            )
            db.session.add(order_item)
        
        db.session.commit()
        
        # Clear cart
        session['cart'] = {}
        
        return jsonify({'message': 'Order placed successfully', 'order_id': order.id})
    
    # GET request - show checkout page
    cart_products = []
    total = 0
    
    for product_id, quantity in cart_items.items():
        product = Product.query.get(int(product_id))
        if product:
            cart_products.append({
                'product': product,
                'quantity': quantity,
                'subtotal': product.price * quantity
            })
            total += product.price * quantity
    
    return render_template('checkout.html', cart_items=cart_products, total=total)

@main_bp.route('/orders')
@login_required
def orders():
    user_orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    return render_template('orders.html', orders=user_orders)
